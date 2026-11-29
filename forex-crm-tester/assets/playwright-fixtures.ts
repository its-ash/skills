import crypto from 'node:crypto';
import { test as base, expect, type APIRequestContext, type BrowserContext, type Page } from '@playwright/test';

export type BrokerRole = 'trader' | 'master_ib' | 'sub_ib' | 'maker' | 'checker' | 'support' | 'sales';

export interface CompositeAccountKey {
  serverId: string;
  login: number;
}

export interface SeededTrader {
  userId: string;
  email: string;
  accessToken: string;
  account: CompositeAccountKey;
  entity: 'CYSEC' | 'FCA' | 'OFFSHORE';
  currency: 'USD' | 'EUR' | 'JPY' | 'KWD' | 'USC';
}

export interface MtDealRecord {
  serverId: string;
  login: number;
  dealTicket: number;
  dealType: string;
  amount: string;
  externalRef?: string;
}

export interface AuditRecord {
  actorId: string;
  checkerId?: string;
  action: string;
  reasonCode?: string;
  mtDealTickets: number[];
}

export interface CrmTestFactory {
  seedTrader(opts?: Partial<{
    entity: SeededTrader['entity'];
    currency: SeededTrader['currency'];
    kycStatus: 'approved' | 'unverified' | 'manual_review_required';
    balance: string;
    credit: string;
    groupMode: 'Hedging' | 'Netting';
  }>): Promise<SeededTrader>;
  authContextFor(role: BrokerRole, token?: string): Promise<BrowserContext>;
  getMtDeals(key: CompositeAccountKey, extRef?: string): Promise<MtDealRecord[]>;
  getAuditLogs(entityId: string): Promise<AuditRecord[]>;
  assertThreeLayerWithdrawal(params: {
    page: Page;
    withdrawalId: string;
    account: CompositeAccountKey;
    expectedBalanceDelta: string;
    expectedCreditDelta?: string;
    expectedMakerId: string;
    expectedCheckerId: string;
  }): Promise<void>;
  cleanup(): Promise<void>;
}

const env = (key: string): string => {
  const val = process.env[key];
  if (!val) throw new Error(`Missing required staging environment variable: ${key}`);
  return val;
};

const uid = (prefix: string): string => `${prefix}_${Date.now()}_${crypto.randomBytes(4).toString('hex')}`;

export const test = base.extend<{ crm: CrmTestFactory }>({
  crm: async ({ browser, request }, use) => {
    const apiBase = env('CRM_STAGING_API_URL');
    const adminToken = env('CRM_STAGING_SEED_TOKEN');
    const createdUserIds: string[] = [];
    const openedContexts: BrowserContext[] = [];

    const api = async <T>(ctx: APIRequestContext, method: string, path: string, data?: unknown, token = adminToken): Promise<T> => {
      const res = await ctx.fetch(`${apiBase}${path}`, {
        method,
        headers: { Authorization: `Bearer ${token}`, 'Content-Type': 'application/json' },
        data,
      });
      expect(res.ok(), `${method} ${path} failed with ${res.status()}`).toBeTruthy();
      return (await res.json()) as T;
    };

    const factory: CrmTestFactory = {
      async seedTrader(opts = {}) {
        const email = `${uid('trader')}@staging.invalid`;
        const seeded = await api<SeededTrader>(request, 'POST', '/qa/seed/trader', {
          email,
          entity: opts.entity ?? 'OFFSHORE',
          currency: opts.currency ?? 'USD',
          kycStatus: opts.kycStatus ?? 'approved',
          balance: opts.balance ?? '1000.00',
          credit: opts.credit ?? '0.00',
          groupMode: opts.groupMode ?? 'Hedging',
        });
        createdUserIds.push(seeded.userId);
        return seeded;
      },

      async authContextFor(role, token) {
        const bearer = token ?? env(`CRM_STAGING_TOKEN_${role.toUpperCase()}`);
        const ctx = await browser.newContext({
          extraHTTPHeaders: { Authorization: `Bearer ${bearer}` },
        });
        openedContexts.push(ctx);
        return ctx;
      },

      async getMtDeals(key, extRef) {
        const qs = new URLSearchParams({
          serverId: key.serverId,
          login: String(key.login),
          ...(extRef ? { externalRef: extRef } : {}),
        });
        return api<MtDealRecord[]>(request, 'GET', `/qa/mt/deals?${qs.toString()}`);
      },

      async getAuditLogs(entityId) {
        return api<AuditRecord[]>(request, 'GET', `/qa/audit/${encodeURIComponent(entityId)}`);
      },

      async assertThreeLayerWithdrawal(p) {
        await expect(p.page.getByTestId(`withdrawal-status-${p.withdrawalId}`)).toHaveText(/approved|completed/i);

        const deals = await factory.getMtDeals(p.account, p.withdrawalId);
        const balDeal = deals.find((d) => d.dealType === 'DEAL_TYPE_BALANCE');
        expect(balDeal, 'Expected MT DEAL_TYPE_BALANCE ticket').toBeDefined();
        expect(balDeal?.amount).toBe(p.expectedBalanceDelta);

        if (p.expectedCreditDelta) {
          const credDeal = deals.find((d) => d.dealType === 'DEAL_TYPE_CREDIT');
          expect(credDeal, 'Expected MT DEAL_TYPE_CREDIT ticket').toBeDefined();
          expect(credDeal?.amount).toBe(p.expectedCreditDelta);
        }

        const logs = await factory.getAuditLogs(p.withdrawalId);
        const approval = logs.find((l) => l.action === 'WITHDRAWAL_APPROVED');
        expect(approval).toBeDefined();
        expect(approval?.actorId).toBe(p.expectedMakerId);
        expect(approval?.checkerId).toBe(p.expectedCheckerId);
        expect(approval?.reasonCode).toBeTruthy();
        expect(approval?.mtDealTickets).toContain(balDeal?.dealTicket);
      },

      async cleanup() {
        await Promise.all(openedContexts.map((c) => c.close()));
        await Promise.all(
          createdUserIds.map((id) =>
            request.delete(`${apiBase}/qa/seed/trader/${encodeURIComponent(id)}`, {
              headers: { Authorization: `Bearer ${adminToken}` },
            }),
          ),
        );
      },
    };

    try {
      await use(factory);
    } finally {
      await factory.cleanup();
    }
  },
});

export { expect };
