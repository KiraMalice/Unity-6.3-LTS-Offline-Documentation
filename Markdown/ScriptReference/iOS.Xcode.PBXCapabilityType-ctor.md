---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/iOS.Xcode.PBXCapabilityType-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/iOS.Xcode.PBXCapabilityType-ctor.html"
source_sha256: dffb26d35a9f3cec8af9f5fdfad0772db39ab241b3e5d20454880736136c1f55
---

# PBXCapabilityType Constructor

## Declaration

```csharp
public PBXCapabilityType(bool requiresEntitlements,
string framework,
bool optionalFramework);
```

### Parameters

| Parameter | Description |
| --- | --- |
| requiresEntitlements | This capability requires an entitlements file therefore we need to add this entitlements file to the code signing entitlement. |
| framework | The frameworks to be added to the project for this capability. If set to null, no frameworks are added. |
| optionalFramework | Set as true to indicate the described frameworks as optional for this capability. The frameworks will only be added to the PBXProject when forced. |

### Description

This object represents what a capability changes in the PBXProject file.

---

## Declaration

```csharp
public PBXCapabilityType(bool requiresEntitlements,
string[] frameworks,
bool optionalFrameworks);
```

### Parameters

| Parameter | Description |
| --- | --- |
| requiresEntitlements | This capability requires an entitlements file therefore we need to add this entitlements file to the code signing entitlement. |
| frameworks | The frameworks to be added to the project for this capability. If set to null, no frameworks are added. |
| optionalFrameworks | Set as true to indicate the described frameworks as optional for this capability. The frameworks will only be added to the PBXProject when forced. |

### Description

This object represents what a capability changes in the PBXProject file.
