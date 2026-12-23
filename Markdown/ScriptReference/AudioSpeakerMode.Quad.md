---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AudioSpeakerMode.Quad.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AudioSpeakerMode.Quad.html"
source_sha256: 940b9d4f96d6e07d482321d4c8ff8f0604e7f8e8693144d08f5abaf313f08be7
---

# [AudioSpeakerMode](AudioSpeakerMode.md).Quad

## Declaration

```csharp

```

### Description

The Quad 4.0 speaker setup which contains four channels.

The Quad 4.0 speaker mode contains four channels:

- Front left
- Front right
- Rear left
- Rear right

Channel count is set to 4. The output layout provides four discrete channels (front and rear pairs of left and right). If a device doesn't support this mode, Unity picks a supported mode (often [AudioSpeakerMode.Stereo](AudioSpeakerMode.Stereo.md)).  
  
This mode is common in fixed installations and museums.   
  
Pros:  
  
- Quad is simple surround for four-speaker setups.  
  
Cons:

- Quad is rare in homes.
- It's harder to test.
- It requires more setup.
