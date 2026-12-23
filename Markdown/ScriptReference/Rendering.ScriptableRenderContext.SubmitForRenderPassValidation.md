---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.ScriptableRenderContext.SubmitForRenderPassValidation.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.ScriptableRenderContext.SubmitForRenderPassValidation.html"
source_sha256: 3638a37bde45b130a835c159016f3779f160edbf857a3b53c5a2ab1c3e9a45b8
---

# [ScriptableRenderContext](Rendering.ScriptableRenderContext.md).SubmitForRenderPassValidation

## Declaration

```csharp
public bool SubmitForRenderPassValidation();
```

### Description

This method submits all the scheduled commands to the rendering loop for validation. The validation checks whether render passes that were started with the [BeginRenderPass](Rendering.ScriptableRenderContext.BeginRenderPass.md) call can execute the scheduled commands.
