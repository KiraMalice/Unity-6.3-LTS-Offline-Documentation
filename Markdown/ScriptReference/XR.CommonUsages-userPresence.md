---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/XR.CommonUsages-userPresence.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/XR.CommonUsages-userPresence.html"
source_sha256: 426ec2275ec4c96f291468674fe0be724e5e6feabcd6dec8c67b825f2cae93d9
---

# [CommonUsages](XR.CommonUsages.md).userPresence

## Declaration

```csharp
public static InputFeatureUsage<bool> userPresence;
```

### Description

Use this property to test whether the user is currently wearing or interacting with the XR device. The exact behavior of this property depends on the device type. While some devices have dedicated proximity sensors, you can generally assume a user is present with the device when this property returns `true`.
