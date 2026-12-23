---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/StaticEditorFlags.ContributeGI.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/StaticEditorFlags.ContributeGI.html"
source_sha256: a24b96fe049ed1cf801680129372c336f5b5afbb687daffeb00dfb817dd07f31
---

# [StaticEditorFlags](StaticEditorFlags.md).ContributeGI

## Declaration

```csharp

```

### Description

Include the target [Mesh Renderer](../Manual/class-MeshRenderer.md) in global illumination calculations.

These calculations take place while precomputing lighting data at bake time. The ContributeGI property exposes the [ReceiveGI](ReceiveGI.md) property. The ContributeGI property only takes effect if you enable a global illumination setting such as [Baked Global Illumination](../Manual/class-LightingSettings.md#MixedLighting.html) or [Enlighten Realtime Global Illumination](../Manual/class-LightingSettings.md#RealtimeLighting.html) for the target Scene. For additional context, see [this tutorial for setting up the Built-in Render Pipeline and lighting](../Manual/BestPracticeLightingPipelines.md) in Unity.

```csharp
using UnityEngine;
using UnityEditor;
public class StaticEditorFlagsExample
{
    [MenuItem("Examples/Create GameObject and set Static Editor Flags")]
    static void CreateGameObjectAndSetStaticEditorFlags()
    {
        // Create a GameObject
        var go = new GameObject("Example");
        // Set the GameObject's StaticEditorFlags
        var flags = StaticEditorFlags.ContributeGI;
        GameObjectUtility.SetStaticEditorFlags(go, flags);
    }
}
```

Additional resources: [GameObjectUtility.SetStaticEditorFlags](GameObjectUtility.SetStaticEditorFlags.md), [GameObject.isStatic](GameObject-isStatic.md).
