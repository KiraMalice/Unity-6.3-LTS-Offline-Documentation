---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Camera.OnPreRender.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Camera.OnPreRender.html"
source_sha256: 87e9906efc3b9a6134a402cf24c5c15ec85cf1f202949ff8a849905a0908bf50
---

# [Camera](Camera.md).OnPreRender()

[Switch to Manual](../Manual/class-Camera.md "Go to Camera Component in the Manual")

## Declaration

```csharp

```

### Description

[Event function](../Manual/event-functions.md) that Unity calls before a Camera renders the scene.

In the Built-in Render Pipeline, Unity calls `OnPreRender` on MonoBehaviours that are attached to the same GameObject as an enabled [Camera](Camera.md) component, just before that Camera renders the scene. For a full description and code example, see [MonoBehaviour.OnPreRender](MonoBehaviour.OnPreRender.md).  
  
For similar functionality that does not require the script to be on the same GameObject as a Camera component, see [Camera.onPreRender](Camera-onPreRender.md).  
  
If you're using a Scriptable Render Pipeline, for example the Universal Render Pipeline, use [RenderPipelineManager](Rendering.RenderPipelineManager.md) instead.
