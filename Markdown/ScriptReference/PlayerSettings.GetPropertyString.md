---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PlayerSettings.GetPropertyString.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PlayerSettings.GetPropertyString.html"
source_sha256: 16a37c19816868fb2f6f95c0796c15ff6bdf835b9eb739addc1150781d64fdab
---

**Method group is Obsolete**

# [PlayerSettings](PlayerSettings.md).GetPropertyString

[Switch to Manual](../Manual/class-PlayerSettings.md "Go to PlayerSettings Component in the Manual")

## Declaration

```csharp
Obsolete 


public static string GetPropertyString(string name,
BuildTargetGroup target);
```

### Parameters

| Parameter | Description |
| --- | --- |
| name | Name of the property. |
| target | BuildTarget for which the property should apply (use default value BuildTargetGroup.Unknown to apply to all targets). |

### Returns

**string**
The current value of the property.

### Description

Returns a PlayerSettings named string property (with an optional build target it should apply to).

Additional resources: SetPropertyString.
