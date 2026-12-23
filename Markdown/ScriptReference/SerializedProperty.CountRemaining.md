---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SerializedProperty.CountRemaining.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SerializedProperty.CountRemaining.html"
source_sha256: a012030cb20d14416ee33211a36d56ecb68875773783d05a59ab4436cead6e09
---

# [SerializedProperty](SerializedProperty.md).CountRemaining

## Declaration

```csharp
public int CountRemaining();
```

### Description

Count remaining visible properties.

This is useful for allocating height for drawing this property and all the following ones. Note that calling this method will move the property forward to the end of the [SerializedObject](SerializedObject.md). If this is not the desired behavior either use [Copy](SerializedProperty.Copy.md) to make a copy of the current property before calling this method or [Reset](SerializedProperty.Reset.md) to reset the property after calling this method.  
  
 Additional resources: [hasVisibleChildren](SerializedProperty-hasVisibleChildren.md), [CountInProperty](SerializedProperty.CountInProperty.md)
