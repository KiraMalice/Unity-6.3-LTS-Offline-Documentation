---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Experimental.Licensing.LicensingUtility.HasEntitlements.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Experimental.Licensing.LicensingUtility.HasEntitlements.html"
source_sha256: 27d65f33a0ed6f81e606cec21b88e672d04a6305d5799945589ce55b1490f6da
---

**Experimental**: this API is experimental and might be changed or removed in the future.

# [LicensingUtility](Experimental.Licensing.LicensingUtility.md).HasEntitlements

## Declaration

```csharp
public static string[] HasEntitlements(string[] entitlements);
```

### Parameters

| Parameter | Description |
| --- | --- |
| entitlements | The requested list of entitlement strings. |

### Returns

**string[]**
Returns a list of entitlement strings that the user is entitled to based on the requested list.

### Description

Checks if the current user is entitled to a list of entitlements.
