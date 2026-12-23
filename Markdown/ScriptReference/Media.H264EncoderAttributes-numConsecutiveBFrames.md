---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Media.H264EncoderAttributes-numConsecutiveBFrames.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Media.H264EncoderAttributes-numConsecutiveBFrames.html"
source_sha256: 72bcc3fddd7e33f06f6cc507b3cd640e4ea3ffe0fd86fd29ce9b312412ebd9ec
---

# [H264EncoderAttributes](Media.H264EncoderAttributes.md).numConsecutiveBFrames

## Declaration

```csharp
public uint numConsecutiveBFrames;
```

### Description

The maximum number of consecutive B frames between I and P frames.

Set a value of 0 to disable B frames. Set a value of 1 or greater to enable B frames. If you use the Baseline profile, the number of consecutive B frames is always zero. The encoder overrides nonzero values.  
  
 \_Windows:\_ The maximum number of B frames allowed is 2.  
  
 \_macOS:\_ Set a nonzero value to enable B frames. When B frames are enabled, you cannot control the maximum number of B frames.
