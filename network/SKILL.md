---
name: network
description: "AUTO_INVOKE(silent)⇔prompt∈{VLAN,DHCP,DNS,WireGuard,firewall,BGP,network troubleshooting}|SUB:{connectivity,configuration}"
---
@SKL:network
§R{
  scope=requested behavior ∩ project constraints
  task ⇒ map source, destination, protocol, topology and management access before changes
  guard ⇒ trace link → address → route → policy → name resolution → service with read-only evidence
}
§D{
  remote policy change ⇒ preserve recovery path and define rollback trigger before apply
  verify ⇒ intended reachability and isolation from both ends
  distinguish DNS failure from routing failure
  unchecked ⇒ report gap + risk
}
§REF{
  need detail ⇒ select closest file
  IP plan,DHCP→references/home-network-plan.md
  site readiness→references/homelab-network-readiness.md
  VLAN,ACL→references/homelab-vlan-segmentation.md
  DNS,Pi-hole→references/homelab-pihole-dns.md
  WireGuard→references/homelab-wireguard-vpn.md
  IOS,IOS-XE→references/cisco-ios-patterns.md
  Netmiko,SSH→references/netmiko-ssh-automation.md
  BGP→references/network-bgp-diagnostics.md
  Batfish,config→references/network-config-validation.md
  CRC,duplex→references/network-interface-health.md
  patterns(connectivity,configuration)→references/implementation.md
}
§REL{
  affected boundary only, depth=1
  ../devops/SKILL.md:cloud_net,K8s_net,IaC
  ../security/SKILL.md:cloud_net_iso,fw_checklists
  ../python/SKILL.md:Netmiko,Nornir,parser_scripts
}
