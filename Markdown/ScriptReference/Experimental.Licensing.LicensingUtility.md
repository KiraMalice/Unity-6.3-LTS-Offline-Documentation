---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Experimental.Licensing.LicensingUtility.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Experimental.Licensing.LicensingUtility.html"
source_sha256: 0efda20c878fa08adaf5b5b0136eb18ccdaed302545ed10c85ae16faca7d4b44
---

**Experimental**: this API is experimental and might be changed or removed in the future.

# LicensingUtility

class in
UnityEditor.Experimental.Licensing

## Declaration

```csharp

```

### Description

Use the Licensing Utility class to request user permissions. User permissions are referred to as entitlements, which are simple strings, ie. "com.unity.editor.ui".

### Static Methods

| Method | Description |
| --- | --- |
| [HasEntitlement](Experimental.Licensing.LicensingUtility.HasEntitlement.md) | Checks if the current user is entitled to a specific entitlement. |
| [HasEntitlements](Experimental.Licensing.LicensingUtility.HasEntitlements.md) | Checks if the current user is entitled to a list of entitlements. |
| [HasEntitlementsExtended](Experimental.Licensing.LicensingUtility.HasEntitlementsExtended.md) | Retrieves extended information about the license file and its contents, including custom data attached to individual entitlements. |
| [InvokeLicenseUpdateCallbacks](Experimental.Licensing.LicensingUtility.InvokeLicenseUpdateCallbacks.md) | Notifies all compononents that have been registered to act upon licensing changes. |
| [UpdateLicense](Experimental.Licensing.LicensingUtility.UpdateLicense.md) | Triggers an update to all available license types found on this machine. |
