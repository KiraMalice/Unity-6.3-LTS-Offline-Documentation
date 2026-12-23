---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/VideoEncodingProfile.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/VideoEncodingProfile.html"
source_sha256: c8ee6a606a26bf179e6e7aa2af43d8de1c4d8965c570692f4294971d6ad9259b
---

# VideoEncodingProfile

enumeration

## Declaration

```csharp

```

### Description

Use the options in this enumeration to change the encoder profile.

H.264 profiles (Baseline, Main, and High) are compression and encoding standards that determine how the [MediaEncoder](Media.MediaEncoder.md) compresses and encodes video files during recording. You can use the `MediaEncoder` to encode clips and choose the encoding profile via C#. The encoding profile you select influences the compatibility and compression efficiency of the H.264 codec. To record video, you can use the [Unity Recorder](https://docs.unity3d.com/Packages/com.unity.recorder@5.1/manual/index.html), which uses the `MediaEncoder` in its implementation, or you can implement your own custom recording logic to work directly with the `MediaEncoder` API.  
  
For a code example, refer to [H264EncoderAttributes](Media.H264EncoderAttributes.md).  
  
This enum isn’t exposed in [VideoClipImporter](VideoClipImporter.md), so when you transcode video clips to H.264 during an import, Unity uses the baseline profile for maximum stability and compatibility.

### Properties

| Property | Description |
| --- | --- |
| [H264Baseline](VideoEncodingProfile.H264Baseline.md) | Encode video with the H.264 Baseline profile, the simplest profile with the broadest device compatibility. |
| [H264Main](VideoEncodingProfile.H264Main.md) | Encode video with the H.264 Main profile, the mid-tier option for standard-definition content. |
| [H264High](VideoEncodingProfile.H264High.md) | Encode video with the H.264 High profile, the most advanced profile for high-definition content. |
