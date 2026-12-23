---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Experimental.Rendering.ScriptableBakedReflectionSystem.Cancel.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Experimental.Rendering.ScriptableBakedReflectionSystem.Cancel.html"
source_sha256: e1622bc346fcdb33a0836e0f321b442506fccf892da5bfc058cf8e2cbb87581f
---

**Experimental**: this API is experimental and might be changed or removed in the future.

# [ScriptableBakedReflectionSystem](Experimental.Rendering.ScriptableBakedReflectionSystem.md).Cancel

## Declaration

```csharp
public void Cancel();
```

### Description

Cancel the running bake jobs.

This implementation does nothing.  
  
Override this method in your own implementation to cancel the running operations in your ScriptableBakedReflectionSystem. See [IScriptableBakedReflectionSystem](Experimental.Rendering.IScriptableBakedReflectionSystem.md).
