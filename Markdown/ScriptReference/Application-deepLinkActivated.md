---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Application-deepLinkActivated.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Application-deepLinkActivated.html"
source_sha256: da70be21888bd7c200a2367be01e313a464fcc0996a4dd9ad4942df6a26034e3
---

# [Application](Application.md).deepLinkActivated

## Declaration

```csharp

```

### Parameters

| Parameter | Description |
| --- | --- |
| value | The deep link URL that activated the application. |

### Description

This event is raised when an application running on Android, iOS, or the Universal Windows Platform (UWP) is activated using a deep link URL.

**Note**: When this delegate is called [Application.absoluteURL](Application-absoluteURL.md) property is also updated.  
  
**Note**: This event never fires on the Web platform. This is because a Web browser page can't act as an application protocol handler for `unitydl://` links.
