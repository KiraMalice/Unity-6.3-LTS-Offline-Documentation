---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.CommandBuffer.IssuePluginCustomTextureUpdateV2.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.CommandBuffer.IssuePluginCustomTextureUpdateV2.html"
source_sha256: d65f4d136c65ed58f827c80c0ea6e308082c2782af97e3471ccffb7069a9d18e
---

# [CommandBuffer](Rendering.CommandBuffer.md).IssuePluginCustomTextureUpdateV2

## Declaration

```csharp
public void IssuePluginCustomTextureUpdateV2(IntPtr callback,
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

Send a texture update event to a native code plugin.
