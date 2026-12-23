---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Editor.CreateEditorWithContext.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Editor.CreateEditorWithContext.html"
source_sha256: 23886eae587051f761b6da6b67cc861b1b0290741020481367d1b274d5ed6d7c
---

# [Editor](Editor.md).CreateEditorWithContext

## Declaration

```csharp
public static Editor CreateEditorWithContext(Object[] targetObjects,
Object context,
Type editorType = null);
```

### Description

Make a custom editor for `targetObject` or `targetObjects` with a context object.

This method is identical to [CreateEditor](Editor.CreateEditor.md) except that the [SerializedObject](SerializedObject.md) will be created using the context object passed as parameter. This context object will be used to store and retrieve the value for ExposedReference types declared on the [SerializedObject](SerializedObject.md).
