---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Camera.OnPreCull.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Camera.OnPreCull.html"
source_sha256: d0a54c2b3bc989e730e6f008dcba5881a9a463467509c15b61912082897f385d
---

# [Camera](Camera.md).OnPreCull()

[Switch to Manual](../Manual/class-Camera.md "Go to Camera Component in the Manual")

## Declaration

```csharp

```

### Description

[Event function](../Manual/event-functions.md) that Unity calls before a Camera culls the scene.

In the Built-in Render Pipeline, Unity calls `OnPreCull` on MonoBehaviours that are attached to the same GameObject as an enabled Camera component, just before performing the culling operation that determines what that Camera can see. For a full description and code example, see [MonoBehaviour.OnPreCull](MonoBehaviour.OnPreCull.md).  
  
For similar functionality that does not require the script to be on the same GameObject as a Camera component, see [Camera.onPreCull](Camera-onPreCull.md).  
  
If you're using a Scriptable Render Pipeline, for example the Universal Render Pipeline, use [RenderPipelineManager](Rendering.RenderPipelineManager.md) instead.
