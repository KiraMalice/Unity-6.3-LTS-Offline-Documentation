---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Handles.DrawingScope.Dispose.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Handles.DrawingScope.Dispose.html"
source_sha256: 28481b6f3ecfb95f26266de189e6391b1cfde72f67bfa1c65804b016096af6c4
---

# [Handles.DrawingScope](Handles.DrawingScope.md).Dispose

## Declaration

```csharp
public void Dispose();
```

### Description

Automatically reverts [Handles.color](Handles-color.md) and [Handles.matrix](Handles-matrix.md) to their values prior to entering the scope, when the scope is exited. You do not need to call this method manually.
