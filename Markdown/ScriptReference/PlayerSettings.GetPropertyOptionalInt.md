---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PlayerSettings.GetPropertyOptionalInt.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PlayerSettings.GetPropertyOptionalInt.html"
source_sha256: 684cc2bf520b45fb9be7c1a7490672e63e91a8b25c272163425e9d9bf5b8ea32
---

**Method group is Obsolete**

# [PlayerSettings](PlayerSettings.md).GetPropertyOptionalInt

[Switch to Manual](../Manual/class-PlayerSettings.md "Go to PlayerSettings Component in the Manual")

## Declaration

```csharp
Obsolete 


public static bool GetPropertyOptionalInt(string name,
ref int value,
BuildTargetGroup target);
```

### Parameters

| Parameter | Description |
| --- | --- |
| name | Name of the property. |
| value | Variable, to which to store the value of the property, if set. |
| target | An optional build target group, to which the property applies. |

### Returns

**bool**
True if property was set and it's value assigned to given variable.

### Description

Searches for property and assigns it's value to given variable.

Property is not required to exist. If it doesn't exist, value variable will not be changed and this method will return false.
