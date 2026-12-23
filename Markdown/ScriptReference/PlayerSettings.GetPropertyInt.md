---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PlayerSettings.GetPropertyInt.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PlayerSettings.GetPropertyInt.html"
source_sha256: 6b07f8decd1087265c25c63053b1e5570aa6782839101603ecb696e2bea591ea
---

**Method group is Obsolete**

# [PlayerSettings](PlayerSettings.md).GetPropertyInt

[Switch to Manual](../Manual/class-PlayerSettings.md "Go to PlayerSettings Component in the Manual")

## Declaration

```csharp
Obsolete 


public static int GetPropertyInt(string name,
BuildTargetGroup target);
```

### Parameters

| Parameter | Description |
| --- | --- |
| name | Name of the property. |
| target | BuildTarget for which the property should apply (use default value BuildTargetGroup.Unknown to apply to all targets). |

### Returns

**int**
The current value of the property.

### Description

Returns a PlayerSettings named int property (with an optional build target it should apply to).

Additional resources: SetPropertyInt.
