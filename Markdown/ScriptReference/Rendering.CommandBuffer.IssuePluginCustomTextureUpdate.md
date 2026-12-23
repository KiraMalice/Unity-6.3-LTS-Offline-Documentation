---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.CommandBuffer.IssuePluginCustomTextureUpdate.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.CommandBuffer.IssuePluginCustomTextureUpdate.html"
source_sha256: fcc8f8be7677ebe35f8ab23575fafb27bb63f5428efed5c8eb2f85cbb82a63c6
---

**Method group is Obsolete**

# [CommandBuffer](Rendering.CommandBuffer.md).IssuePluginCustomTextureUpdate

## Declaration

```csharp
Obsolete 


public void IssuePluginCustomTextureUpdate(IntPtr callback,
Texture targetTexture,
uint userData);
```

### Parameters

| Parameter | Description |
| --- | --- |
| callback | Native code callback to queue for Unity's renderer to invoke. |
| targetTexture | Texture resource to be updated. |
| userData | User data to send to the native plugin. |

### Description

Deprecated. Use CommandBuffer.IssuePluginCustomTextureUpdateV2 instead.

Send a texture update event to a native code plugin.
