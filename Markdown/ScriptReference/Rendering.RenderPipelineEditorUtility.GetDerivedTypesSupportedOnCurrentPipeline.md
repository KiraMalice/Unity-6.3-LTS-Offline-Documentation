---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.RenderPipelineEditorUtility.GetDerivedTypesSupportedOnCurrentPipeline.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.RenderPipelineEditorUtility.GetDerivedTypesSupportedOnCurrentPipeline.html"
source_sha256: 84d7bb564182fd21f65a4bff535428b24a00ca5aca52e280529bdffd9fdce5de
---

# [RenderPipelineEditorUtility](Rendering.RenderPipelineEditorUtility.md).GetDerivedTypesSupportedOnCurrentPipeline

## Declaration

```csharp
public static Type[] GetDerivedTypesSupportedOnCurrentPipeline();
```

### Returns

**Type[]**
Child types of the base type supported on current pipeline.

### Description

Returns the types that're children of `T` and have a [SupportedOnRenderPipelineAttribute](Rendering.SupportedOnRenderPipelineAttribute.md) corresponding to the render pipeline you're using. Order of the return types is arbitrary.

```csharp
using UnityEditor.Rendering;
using UnityEngine;
using UnityEngine.Rendering;

public interface IBaseClass
{
}

[SupportedOnRenderPipeline]
public class SupportedOnClass : IBaseClass
{
}

public class BehaviourTest : MonoBehaviour
{
    void Start()
    {
        var types = RenderPipelineEditorUtility.GetDerivedTypesSupportedOnCurrentPipeline<IBaseClass>();
        foreach (var type in types)
        {
            Debug.Log($"{type.Name} is supported on current Render Pipeline.");
        }
    }
}
```

Additional resources: [SupportedOnRenderPipelineAttribute](Rendering.SupportedOnRenderPipelineAttribute.md).
