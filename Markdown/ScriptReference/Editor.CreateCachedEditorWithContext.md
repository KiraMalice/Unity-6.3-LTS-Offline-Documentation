---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Editor.CreateCachedEditorWithContext.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Editor.CreateCachedEditorWithContext.html"
source_sha256: 9cfad31210951396ea1cb49b3f5209c7a9d1fc577d88127ee05f7afa89f8a67d
---

# [Editor](Editor.md).CreateCachedEditorWithContext

## Declaration

```csharp
public static void CreateCachedEditorWithContext(Object targetObject,
Object context,
Type editorType,
ref Editor previousEditor);
```

## Declaration

```csharp
public static void CreateCachedEditorWithContext(Object[] targetObjects,
Object context,
Type editorType,
ref Editor previousEditor);
```

### Description

Creates a cached editor using a context object.

This method is similar to [CreateCachedEditor](Editor.CreateCachedEditor.md) except that the [SerializedObject](SerializedObject.md) is created with the context object passed as a parameter. This context object stores and retrieves the value for the ExposedReference types declared on the [SerializedObject](SerializedObject.md).
