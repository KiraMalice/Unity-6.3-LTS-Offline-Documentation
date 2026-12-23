---
unity_version: "6000.3"
documentation_set: "Manual"
source_html: "Manual/AudioFiles-compatibility.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/Manual/AudioFiles-compatibility.html"
source_sha256: 44be88007f1186aec21e274002adefe30a4f843e788072516322365ce6815953
---

# Audio file compatibility

Unity supports various audio file formats and you can import and use these files as [Audio Clips](class-AudioClip.md).

This page gives an overview about the audio file formats Unity supports. For instructions on how to import an audio file, refer to [Import audio files into Unity](AudioFiles-import.md).

For information about how Unity encodes your files once they are imported, refer to [Audio file compression in Unity](AudioFiles-compression.md).

## Supported audio file formats

Unity supports mono, stereo, and multichannel audio assets up to eight channels.

You can import the following audio file formats into Unity:

| **Format** | **Extensions** |
| --- | --- |
| MPEG layer 3 | .mp3 |
| Audio Interchange File Format | .aiff / .aif |
| Microsoft Wave | .wav |
| Ogg Vorbis | .ogg |
| Free Lossless Audio Codec (FLAC) | .flac |

Unity also lets you import [tracker modules](TrackerModules.md) in the following formats:

| **Format** | **Extensions** |
| --- | --- |
| Ultimate Soundtracker module | .mod |
| FastTracker 2 module | .xm |
| Impulse Tracker module | .it |
| Scream Tracker module | .s3m |

The tracker module assets behave the same way as any other audio assets in Unity although no waveform preview is available in the asset import inspector.

## Additional resources

- [Audio Overview](AudioOverview.md)
- [Audio files](AudioFiles.md)
- [Introduction to audio files](AudioFiles-introduction.md)
- [Audio file compression in Unity](AudioFiles-compression.md)
- [Import audio files into Unity](AudioFiles-import.md)
- [Audio Clip Import Settings reference](class-AudioClip.md)
