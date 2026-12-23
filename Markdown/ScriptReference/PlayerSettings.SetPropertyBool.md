---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PlayerSettings.SetPropertyBool.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PlayerSettings.SetPropertyBool.html"
source_sha256: 446205c4461c1177204bb868507ed31a1b1da816afac1c708f55139e9e764529
---

**Method group is Obsolete**

# [PlayerSettings](PlayerSettings.md).SetPropertyBool

[Switch to Manual](../Manual/class-PlayerSettings.md "Go to PlayerSettings Component in the Manual")

## Declaration

```csharp
Obsolete 


public static void SetPropertyBool(string name,
bool value,
BuildTargetGroup target);
```

### Parameters

| Parameter | Description |
| --- | --- |
| name | Name of the property. |
| value | Value of the property (bool). |
| target | BuildTarget for which the property should apply (use default value BuildTargetGroup.Unknown to apply to all targets). |

### Description

This is now obsolete. Use an explicit API instead. For example, PlayerSettings.WebGL.useEmbeddedResources.

Additional resources: GetPropertyBool.
