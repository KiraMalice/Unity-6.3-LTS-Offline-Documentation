---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PlayerSettings.GetPropertyOptionalBool.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PlayerSettings.GetPropertyOptionalBool.html"
source_sha256: d37a1aaee1fbd6ff56db2e0e933d85fc1f41cbf69de718edf3d296ce4b434ba1
---

**Method group is Obsolete**

# [PlayerSettings](PlayerSettings.md).GetPropertyOptionalBool

[Switch to Manual](../Manual/class-PlayerSettings.md "Go to PlayerSettings Component in the Manual")

## Declaration

```csharp
Obsolete 


public static bool GetPropertyOptionalBool(string name,
ref bool value,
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
