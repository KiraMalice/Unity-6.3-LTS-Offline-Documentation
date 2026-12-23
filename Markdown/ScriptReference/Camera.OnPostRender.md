---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Camera.OnPostRender.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Camera.OnPostRender.html"
source_sha256: 370f0a00e94030de91f31b0dfa9d6fa397553a53c8123b2512fad6e7583373b4
---

# [Camera](Camera.md).OnPostRender()

[Switch to Manual](../Manual/class-Camera.md "Go to Camera Component in the Manual")

## Declaration

```csharp

```

### Description

[Event function](../Manual/event-functions.md) that Unity calls after a Camera renders the scene.

In the Built-in Render Pipeline, Unity calls `OnPostRender` on MonoBehaviours that are attached to the same GameObject as an enabled Camera component, just after that Camera renders the scene. For a full description and code example, see [MonoBehaviour.OnPostRender](MonoBehaviour.OnPostRender.md).  
  
For similar functionality that does not require the script to be on the same GameObject as a Camera component, see [Camera.onPostRender](Camera-onPostRender.md).  
  
If you're using a Scriptable Render Pipeline, for example the Universal Render Pipeline, use [RenderPipelineManager](Rendering.RenderPipelineManager.md) instead.
