---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/WWW.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/WWW.html"
source_sha256: d4b75dcfd8155e189b7fd7bc42004cab4deb7ada5527fa8ce160c31ac7d9f38e
---

**Method group is Obsolete**

# WWW

class in
UnityEngine

/

Inherits from:[CustomYieldInstruction](CustomYieldInstruction.md)

/

Implemented in:[UnityEngine.UnityWebRequestWWWModule](UnityEngine.UnityWebRequestWWWModule.md)

## Declaration

```csharp
Obsolete
```

### Description

Simple access to web pages.

Obsolete: WWW has been replaced with [UnityWebRequest](Networking.UnityWebRequest.md).  
  
This is a small utility module for retrieving the contents of URLs.  
  
You start a download in the background by calling `WWW(url)` which returns a new WWW object.  
  
You can inspect the `isDone` property to see if the download has completed or yield
the download object to automatically wait until it is (without blocking the rest of the game).  
  
Use it if you want to get some data from a web server for integration with a game
such as highscore lists or calling home for some reason. There is also functionality
to create textures from images downloaded from the web and to stream & load new web
player data files.  
  
The WWW class can be used to send both GET and POST requests to the server. The WWW class will use GET
by default and POST if you supply a postData parameter.  
  
Additional resources: [WWWForm](WWWForm.md) for a way to build valid form data for the postData parameter.  
  
**Note:** URLs passed to WWW class must be '%' escaped.  
  
**Notes** **http://**, **https://** and **file://** protocols are supported on iPhone.
**ftp://** protocol support is limited to anonymous downloads only. Other protocols are not supported.  
  
**Note:** When using file protocol on Windows and Windows Store Apps for accessing local files, you have to specify **file:///** (with three slashes).

```csharp
// Get the Unity logo as a texture from the Unity website
using UnityEngine;
using System.Collections;

public class ExampleClass : MonoBehaviour
{
    public string url = "https://unity3d.com/files/images/ogimg.jpg";
    IEnumerator Start()
    {
        using (WWW www = new WWW(url))
        {
            yield return www;
            Renderer renderer = GetComponent<Renderer>();
            renderer.material.mainTexture = www.texture;
        }
    }
}
```

### Inherited Members

### Properties

| Property | Description |
| --- | --- |
| [keepWaiting](CustomYieldInstruction-keepWaiting.md) | Indicates if coroutine should be kept suspended. |
