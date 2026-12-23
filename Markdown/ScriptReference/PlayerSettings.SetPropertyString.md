---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PlayerSettings.SetPropertyString.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PlayerSettings.SetPropertyString.html"
source_sha256: be97fb7f397486c852cc037436e8cb54ef1df23e2866be03aa54170bc04fd9aa
---

**Method group is Obsolete**

# [PlayerSettings](PlayerSettings.md).SetPropertyString

[Switch to Manual](../Manual/class-PlayerSettings.md "Go to PlayerSettings Component in the Manual")

## Declaration

```csharp
Obsolete 


public static void SetPropertyString(string name,
string value,
BuildTargetGroup target);
```

### Parameters

| Parameter | Description |
| --- | --- |
| name | Name of the property. |
| value | Value of the property (string). |
| target | BuildTarget for which the property should apply (use default value BuildTargetGroup.Unknown to apply to all targets). |

### Description

Sets a PlayerSettings named string property.

Additional resources: GetPropertyString.
