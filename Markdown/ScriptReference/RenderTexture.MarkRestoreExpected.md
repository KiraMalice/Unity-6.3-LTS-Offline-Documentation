---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/RenderTexture.MarkRestoreExpected.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/RenderTexture.MarkRestoreExpected.html"
source_sha256: b882f7fea5c5a5981fe27af271d2d872924c82b853ad68cbcc058939093c3ae5
---

**Method group is Obsolete**

# [RenderTexture](RenderTexture.md).MarkRestoreExpected

[Switch to Manual](../Manual/class-RenderTexture.md "Go to RenderTexture Component in the Manual")

## Declaration

```csharp
Obsolete 


public void MarkRestoreExpected();
```

### Description

Indicate that there's a RenderTexture restore operation expected.

When in mobile graphics emulation mode, Unity issues warnings when a RenderTexture "restore" operation is performed. Restore happens when rendering into a texture, without clearing or discarding ([DiscardContents](RenderTexture.DiscardContents.md)) it first. This is a costly operation on many mobile GPUs and multi-GPU systems and best should be avoided.  
  
However, if your rendering effect absolutely needs a RenderTexture restore, you can call this function to indicate that yes, a restore is expected, and Unity will not issue a warning here.
