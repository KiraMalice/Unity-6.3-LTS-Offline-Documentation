---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/WWW-oggVorbis.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/WWW-oggVorbis.html"
source_sha256: 6bc18361d64580f73b10fe9950345bf2fd203fe33cbbaf0f30eaa928bdfe076b
---

**Removed**

# [WWW](WWW.md).oggVorbis

## Declaration

```csharp
Obsolete 

public Object oggVorbis;
```

### Description

Load an Ogg Vorbis file into the audio clip.

If the stream has not been downloaded completely, null will be returned.
Use isDone or `yield` to see if the data is available.  
  
Additional resources: [AudioClip](AudioClip.md), [AudioSource](AudioSource.md).

```csharp
using UnityEngine;
using System.Collections;

[RequireComponent(typeof(AudioSource))]
public class ExampleClass : MonoBehaviour
{
    string path = "http://ia301106.us.archive.org/2/items/abird2005-02-10/abird2005-02-10t02.ogg";

    IEnumerator Start()
    {
        // Start downloading
        using (var download = new WWW(path))
        {
            // Wait for download to finish
            yield return download;
            // Create ogg vorbis file
            var clip = download.GetAudioClip();
            // Play it
            if (clip != null)
            {
                GetComponent<AudioSource>().clip = clip;
                GetComponent<AudioSource>().Play();
            }
            else     // Handle error
            {
                Debug.Log("Ogg vorbis download failed. (Incorrect link?)");
            }
        }
    }
}
```
