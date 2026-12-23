---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Experimental.Licensing.LicensingUtility.HasEntitlement.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Experimental.Licensing.LicensingUtility.HasEntitlement.html"
source_sha256: 9e6fc174ea4cd4e102ea71e875185c681d37a4709573d68bc70694d9b522f458
---

**Experimental**: this API is experimental and might be changed or removed in the future.

# [LicensingUtility](Experimental.Licensing.LicensingUtility.md).HasEntitlement

## Declaration

```csharp
public static bool HasEntitlement(string entitlement);
```

### Parameters

| Parameter | Description |
| --- | --- |
| entitlement | The requested entitlement string. |

### Returns

**bool**
Returns true if the user is entitled to the entitlement string. Returns false otherwise.

### Description

Checks if the current user is entitled to a specific entitlement.
