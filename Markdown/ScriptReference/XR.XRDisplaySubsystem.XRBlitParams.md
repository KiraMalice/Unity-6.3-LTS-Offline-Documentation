---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/XR.XRDisplaySubsystem.XRBlitParams.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/XR.XRDisplaySubsystem.XRBlitParams.html"
source_sha256: 93c173c09e09b5d1a779cf8def9bc6583db43aa99b11562b3286137aeb408ad5
---

# XRBlitParams

struct in
UnityEngine.XR

/

Implemented in:[UnityEngine.XRModule](UnityEngine.XRModule.md)

## Declaration

```csharp

```

### Description

This struct holds data for a single blit operation.

### Properties

| Property | Description |
| --- | --- |
| [destRect](XR.XRDisplaySubsystem.XRBlitParams-destRect.md) | Destination Rect area that the blit operation wants to blit to. |
| [foveatedRenderingInfo](XR.XRDisplaySubsystem.XRBlitParams-foveatedRenderingInfo.md) | A pointer to a native struct containing platform-specific data for foveated rendering. |
| [srcHdrColorGamut](XR.XRDisplaySubsystem.XRBlitParams-srcHdrColorGamut.md) | The ColorGamut of the source texture if srcHdrEncoded is true. |
| [srcHdrEncoded](XR.XRDisplaySubsystem.XRBlitParams-srcHdrEncoded.md) | Specifies whether the source texture is encoded for use with an HDR display and might require decoding during the blit process. |
| [srcHdrMaxLuminance](XR.XRDisplaySubsystem.XRBlitParams-srcHdrMaxLuminance.md) | The maximum luminance in nits of the encoding used for the source texture if srcHdrEncoded is true. |
| [srcRect](XR.XRDisplaySubsystem.XRBlitParams-srcRect.md) | Source Rect area that the blit operation wants to blit from. |
| [srcTex](XR.XRDisplaySubsystem.XRBlitParams-srcTex.md) | Source render texture that the blit operation wants to blit from. |
| [srcTexArraySlice](XR.XRDisplaySubsystem.XRBlitParams-srcTexArraySlice.md) | Describes source texture's desired array slice. Texture2D will have array slice 1. |
