---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Editor-targets.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Editor-targets.html"
source_sha256: 9d58825c538c50ecd5fa3e5f88ea7a079295b24a29cf0bbcb2f925fdc8ae2878
---

# [Editor](Editor.md).targets

## Declaration

```csharp
public Object[] targets;
```

### Description

An array of all the object being inspected.

For editors that support multi-object editing, you can use the targets property in [OnInspectorGUI](Editor.OnInspectorGUI.md). However, it is better to use the [serializedObject](Editor-serializedObject.md), as described on the page about the [Editor](Editor.md) class.  
  
Additional resources: [serializedObject](Editor-serializedObject.md), [Editor](Editor.md) class.
