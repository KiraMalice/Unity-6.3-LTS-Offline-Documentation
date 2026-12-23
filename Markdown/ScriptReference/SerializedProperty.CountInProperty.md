---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SerializedProperty.CountInProperty.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SerializedProperty.CountInProperty.html"
source_sha256: 8037eea7e78d122b18af5b25af99c122a280e245eab81f2bdabd7940441f746c
---

# [SerializedProperty](SerializedProperty.md).CountInProperty

## Declaration

```csharp
public int CountInProperty();
```

### Description

Count visible children of this property, including this property itself.

This is useful for allocating height for drawing this property including its children. Note that calling the method will move the property forward, so if this is not the desired behavior make a copy of the property before calling the method using [Copy](SerializedProperty.Copy.md).  
  
 Additional resources: [hasVisibleChildren](SerializedProperty-hasVisibleChildren.md), [CountRemaining](SerializedProperty.CountRemaining.md)
