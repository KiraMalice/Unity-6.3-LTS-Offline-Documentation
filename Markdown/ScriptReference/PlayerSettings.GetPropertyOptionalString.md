---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PlayerSettings.GetPropertyOptionalString.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PlayerSettings.GetPropertyOptionalString.html"
source_sha256: 3202a61ed44c4edf4d085f02e0c5ad892bb161e0dd429b60a010cd3d5179e4e4
---

**Method group is Obsolete**

# [PlayerSettings](PlayerSettings.md).GetPropertyOptionalString

[Switch to Manual](../Manual/class-PlayerSettings.md "Go to PlayerSettings Component in the Manual")

## Declaration

```csharp
Obsolete 


public static bool GetPropertyOptionalString(string name,
ref string value,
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
