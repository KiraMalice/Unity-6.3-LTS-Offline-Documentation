---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PlayerSettings.SetPropertyInt.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PlayerSettings.SetPropertyInt.html"
source_sha256: 3a6e962f31bbad51b0536ace1a84af6e7ee075c992db4a683192ed86cd44a952
---

**Method group is Obsolete**

# [PlayerSettings](PlayerSettings.md).SetPropertyInt

[Switch to Manual](../Manual/class-PlayerSettings.md "Go to PlayerSettings Component in the Manual")

## Declaration

```csharp
Obsolete 


public static void SetPropertyInt(string name,
int value,
BuildTargetGroup target);
```

### Parameters

| Parameter | Description |
| --- | --- |
| name | Name of the property. |
| value | Value of the property (int). |
| target | BuildTarget for which the property should apply (use default value BuildTargetGroup.Unknown to apply to all targets). |

### Description

Sets a PlayerSettings named int property.

Additional resources: GetPropertyInt.
