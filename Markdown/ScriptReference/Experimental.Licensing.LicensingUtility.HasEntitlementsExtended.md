---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Experimental.Licensing.LicensingUtility.HasEntitlementsExtended.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Experimental.Licensing.LicensingUtility.HasEntitlementsExtended.html"
source_sha256: ed5356dbbe2eacf865ec2603c25000a6066df9842bc92feb513cfd3384742a44
---

**Experimental**: this API is experimental and might be changed or removed in the future.

# [LicensingUtility](Experimental.Licensing.LicensingUtility.md).HasEntitlementsExtended(string[], bool includeCustomData)

## Declaration

```csharp

```

### Parameters

| Parameter | Description |
| --- | --- |
| entitlements | The list of entitlements for which we want extended information. |
| includeCustomData | If we wish to include custom data in the response |

### Returns

**void**
Returns a list of [EntitlementInfo](Experimental.Licensing.EntitlementInfo.md) data structures for each of the requested entitlements, if available.

### Description

Retrieves extended information about the license file and its contents, including custom data attached to individual entitlements.
