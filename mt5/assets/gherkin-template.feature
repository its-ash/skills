@P0-critical @money-movement @bonus-credit @mt5-sync @req:TRD-09
Feature: Proportional Credit Bonus Removal on Withdrawal
  As a regulated or offshore brokerage CRM
  I must enforce credit bonus deduction and post-deduction margin floors before approving withdrawals
  So that bonus credit is never withdrawn as cash and open positions are not silently stopped out

  Background:
    Given the target MT5 server runs in "Hedging" group mode with broker timezone "GMT+2/GMT+3 US-DST"
    And all test actors and MT5 accounts are seeded dynamically via staging API fixtures

  @P0-critical @mt5-sync @audit
  Scenario: Partial withdrawal removes proportional credit and evaluates margin floor
    Given a KYC-approved Trader on an Offshore entity with composite account key "(MT5-Live-01, <login>)"
    And the MT5 account holds Balance 1000.00 USD and Credit 1000.00 USD (Equity 2000.00 USD)
    And the Trader holds an open 1.00 lot EURUSD position locking 1200.00 USD margin
    When the Trader requests a 250.00 USD withdrawal via Client Cabinet
    Then the UI displays the proportional 250.00 USD credit deduction warning
    And the CRM evaluates post-deduction Equity (1500.00 USD / 1200.00 USD = 125% margin level) against the broker withdrawal floor
    And if rejected, neither DEAL_TYPE_BALANCE nor DEAL_TYPE_CREDIT is posted on MT5
    And if approved by a distinct Finance Checker, MT5 posts separate DEAL_TYPE_BALANCE (-250.00) and DEAL_TYPE_CREDIT (-250.00) tickets
    And the CRM double-entry ledger balances with Sum(Debits) == Sum(Credits)
    And the immutable audit log records Maker ID, Checker ID, reason code, and both MT5 deal tickets

  @P0-critical @rbac @four-eye @req:OPS-04
  Scenario: Maker cannot self-approve withdrawal and Support role is denied
    Given a pending withdrawal held by Payments Maker with PSP evidence attached
    When the same Maker calls the withdrawal approval API directly
    Then the server responds with HTTP 403 Forbidden and posts zero MT5 deals
    When a Support-only staff user calls the withdrawal approval API directly
    Then the server responds with HTTP 403 Forbidden and records the denied attempt in the audit log

  @P1-high @boundary @minor-units @req:TRD-07
  Scenario Outline: Currency minor-unit precision and Cent (USC) account scaling
    Given a KYC-approved Trader with MT5 account currency "<currency>"
    When the Trader deposits "<deposit_usd>" USD equivalent via verified PSP webhook
    Then MT5 posts exact DEAL_TYPE_BALANCE "<expected_mt_credit>" in "<currency>"
    And CRM USD financial reporting records "<expected_crm_usd>" USD with zero truncation drift

    Examples:
      | currency | deposit_usd | expected_mt_credit | expected_crm_usd |
      | JPY      | 100.00      | 15000              | 100.00           |
      | USD      | 100.00      | 100.00             | 100.00           |
      | KWD      | 100.00      | 30.750             | 100.00           |
      | USC      | 100.00      | 10000.00           | 100.00           |
