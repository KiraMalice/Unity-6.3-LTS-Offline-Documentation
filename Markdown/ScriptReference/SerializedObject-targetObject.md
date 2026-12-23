---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SerializedObject-targetObject.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SerializedObject-targetObject.html"
source_sha256: 830c4f3851bfd9f8ee44668e4b6874d66f6602e37585e1d1abc51b337f9ed658
---

# [SerializedObject](SerializedObject.md).targetObject

## Declaration

```csharp
public Object targetObject;
```

### Description

The inspected object (Read Only).

When multi-object editing, the targetObject property will just return the first of the edited objects.
To get all the objects, use the [targetObjects](SerializedObject-targetObjects.md) property instead.
