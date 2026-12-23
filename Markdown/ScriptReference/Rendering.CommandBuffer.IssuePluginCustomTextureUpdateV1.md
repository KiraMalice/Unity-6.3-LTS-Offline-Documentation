---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.CommandBuffer.IssuePluginCustomTextureUpdateV1.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.CommandBuffer.IssuePluginCustomTextureUpdateV1.html"
source_sha256: 5baaf6bbff1392e857903f2190044290df7d05e0b2498dde01adc917e2694722
---

**Method group is Obsolete**

# [CommandBuffer](Rendering.CommandBuffer.md).IssuePluginCustomTextureUpdateV1

## Declaration

```csharp
Obsolete 


public void IssuePluginCustomTextureUpdateV1(IntPtr callback,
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
