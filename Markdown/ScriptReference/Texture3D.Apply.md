---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Texture3D.Apply.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Texture3D.Apply.html"
source_sha256: cdaf91500b138193fbbacf019ac55b3f1e705f5fb66b781600bfa449ad6fad0f
---

# [Texture3D](Texture3D.md).Apply

[Switch to Manual](../Manual/class-Texture3D.md "Go to Texture3D Component in the Manual")

## Declaration

```csharp
public void Apply(bool updateMipmaps = true,
bool makeNoLongerReadable = false);
```

### Parameters

| Parameter | Description |
| --- | --- |
| updateMipmaps | When the value is `true`, Unity recalculates mipmap levels, using mipmap level 0 as the source. The default value is `true`. |
| makeNoLongerReadable | When the value is `true`, Unity deletes the texture in CPU memory after it uploads it to the GPU, and sets [isReadable](Texture-isReadable.md) to `false`. The default value is `false`. |

### Description

Copies changes you've made in a CPU texture to the GPU.

For most types of textures, Unity can store a copy of the texture in both CPU and GPU memory.  
  
The CPU copy is optional. If the CPU copy exists, you can read from and write to the CPU copy more flexibly than the GPU copy, for example using [GetPixels](Texture3D.GetPixels.md). But to render the updated texture, you must use `Apply` to copy it from the CPU to the GPU.  
  
If you set `makeNoLongerReadable` to `true`, Unity deletes the CPU copy of the texture after it uploads it to the GPU.  
  
You usually only set `updateMipmaps` to `false` if you've already updated the mipmap levels, for example using [SetPixels](Texture3D.SetPixels.md).  
  
`Apply` is an expensive operation because it copies all the pixels in the texture even if you've only changed some of the pixels, so change as many pixels as possible before you call it.
