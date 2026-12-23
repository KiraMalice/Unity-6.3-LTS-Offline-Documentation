---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GL.InvalidateState.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GL.InvalidateState.html"
source_sha256: ba5e7540bccd89ad2bc8b4bceb1265d5ceb994477822740234d55f13207ff5c8
---

# [GL](GL.md).InvalidateState

## Declaration

```csharp
public static void InvalidateState();
```

### Description

Invalidate the internally cached render state.

This invalidates any cached render state tied to the active graphics API.
If for example a (native) plugin alters the render state settings
then Unity's rendering engine must be made aware of that.  
  
Additional resources: [GL.IssuePluginEvent](GL.IssuePluginEvent.md).
