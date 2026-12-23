---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ImageConversion.EncodeArrayToEXR.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ImageConversion.EncodeArrayToEXR.html"
source_sha256: 1b0166fcfcfd616b050fc76c0f542e67c603a40bf0155060a36f336a9394c277
---

# [ImageConversion](ImageConversion.md).EncodeArrayToEXR

## Declaration

```csharp
public static byte[] EncodeArrayToEXR(Array array,
Experimental.Rendering.GraphicsFormat format,
uint width,
uint height,
uint rowBytes,
Texture2D.EXRFlags flags);
```

### Parameters

| Parameter | Description |
| --- | --- |
| array | The byte array to convert. |
| format | The pixel format of the image data. |
| width | The width of the image data in pixels. |
| height | The height of the image data in pixels. |
| rowBytes | The length of a single row in bytes. The default is 0, which means Unity calculates the length automatically. |
| flags | Flags used to control compression and the output format. The default is [Texture2D.EXRFlags.None](Texture2D.EXRFlags.None.md) |

### Description

Encodes this array into the EXR format.

This function returns a byte array which is the EXR file data. You can store the encoded data as a file or send it over the network without further processing.  
  
 This function does not work on any compressed format.
Although it is best to use this function for HDR texture formats (either 16-bit or 32-bit floats), it can be used with other formats (and the data is converted on the fly).
The default output format is uncompressed 16-bit float EXR and can be controlled using the passed in flags.
The encoded EXR data will only contain an alpha channel when the passed-in format has one. For single-channel red textures ( `R8`, `R16`, `RFloat` and `RHalf` ), the encoded data will be in grayscale mode.  
  
 This method is thread safe.

```csharp
// Saves screenshot as EXR file.
using System.Collections;
using System.IO;
using UnityEngine;

public class EXRScreenSaver : MonoBehaviour
{
    // Take a shot immediately
    IEnumerator Start()
    {
        yield return SaveScreenEXR();
    }

    IEnumerator SaveScreenEXR()
    {
        // Read the screen buffer after rendering is complete
        yield return new WaitForEndOfFrame();

        // Create a texture in RGBAFloat format the size of the screen
        int width = Screen.width;
        int height = Screen.height;
        Texture2D tex = new Texture2D(width, height, TextureFormat.RGBAFloat, false);

        // Read the screen contents into the texture
        tex.ReadPixels(new Rect(0, 0, width, height), 0, 0);
        tex.Apply();

        // Encode the bytes in EXR format
        byte[] bytes = ImageConversion.EncodeArrayToEXR(tex.GetRawTextureData(), tex.graphicsFormat, (uint)width, (uint)height);
        Object.Destroy(tex);

        // Write the returned byte array to a file in the project folder
        File.WriteAllBytes(Application.dataPath + "/../SavedScreen.exr", bytes);
    }
}
```

Additional resources: [EncodeToEXR](ImageConversion.EncodeToEXR.md), [EncodeNativeArrayToEXR](ImageConversion.EncodeNativeArrayToEXR.md), [EncodeArrayToPNG](ImageConversion.EncodeArrayToPNG.md), [EncodeArrayToJPG](ImageConversion.EncodeArrayToJPG.md), [EncodeArrayToTGA](ImageConversion.EncodeArrayToTGA.md).
