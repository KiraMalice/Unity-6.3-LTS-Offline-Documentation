---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PlayerSettings.GetPropertyBool.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PlayerSettings.GetPropertyBool.html"
source_sha256: f4b9abee1562e8c986feb866c4d47d99f65e8b63cedd223b8725089e7a77faf8
---

**Method group is Obsolete**

# [PlayerSettings](PlayerSettings.md).GetPropertyBool

[Switch to Manual](../Manual/class-PlayerSettings.md "Go to PlayerSettings Component in the Manual")

## Declaration

```csharp
Obsolete 


public static bool GetPropertyBool(string name,
BuildTargetGroup target);
```

### Parameters

| Parameter | Description |
| --- | --- |
| name | Name of the property. |
| target | BuildTarget for which the property should apply (use default value BuildTargetGroup.Unknown to apply to all targets). |

### Returns

**bool**
The current value of the property.

### Description

This is now obsolete. Use an explicit API instead. For example, PlayerSettings.WebGL.useEmbeddedResources.

Additional resources: SetPropertyBool.
