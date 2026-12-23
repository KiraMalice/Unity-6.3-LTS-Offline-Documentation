---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Editor-serializedObject.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Editor-serializedObject.html"
source_sha256: affc54ce7b55771aebc2b9bc3d6450f6447f322de48a8797ab7e94838bb0a353
---

# [Editor](Editor.md).serializedObject

## Declaration

```csharp
public SerializedObject serializedObject;
```

### Description

A [SerializedObject](SerializedObject.md) representing the object or objects being inspected.

Use the serializedObject inside the [OnInspectorGUI](Editor.OnInspectorGUI.md) function of a custom Editor, as described on the page about the [Editor](Editor.md) class.  
  
Do not use the serializedObject inside [OnSceneGUI](Editor.OnSceneGUI.md) or [OnPreviewGUI](Editor.OnPreviewGUI.md). Use the target property directly in those callback functions instead.  
  
Additional resources: [Editor](Editor.md) class, [SerializedObject](SerializedObject.md) class.
