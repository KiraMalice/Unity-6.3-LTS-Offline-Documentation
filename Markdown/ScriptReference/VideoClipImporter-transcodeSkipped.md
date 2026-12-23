---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/VideoClipImporter-transcodeSkipped.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/VideoClipImporter-transcodeSkipped.html"
source_sha256: b999b622f37bb252bea768cf6361b7cec23b0a181e06caebbd25c33826050c4f
---

# [VideoClipImporter](VideoClipImporter.md).transcodeSkipped

## Declaration

```csharp
public bool transcodeSkipped;
```

### Description

Returns true if transcoding was skipped during import, false otherwise. (Read Only)  
  
When [VideoImporterTargetSettings.enableTranscoding](VideoImporterTargetSettings-enableTranscoding.md) is set to true, the resulting transcoding operation done at import time may be quite long, up to many hours depending on source resolution and content duration. An option to skip this process is offered in the asset import progress bar. When skipped, the transcoding instead provides a non-transcoded verision of the asset. However, the importer settings stay intact so this property can be inspected to detect the incoherence with the generated artifact.  
  
Re-importing without stopping the transcode process, or with transcode turned off, causes this property to become false.
