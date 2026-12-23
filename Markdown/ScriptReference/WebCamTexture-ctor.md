---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/WebCamTexture-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/WebCamTexture-ctor.html"
source_sha256: fc91802bc60a8f9212569188c409c25a8cff3082d161efa037970413a074bb93
---

# WebCamTexture Constructor

## Declaration

```csharp
public WebCamTexture();
```

## Declaration

```csharp
public WebCamTexture(int requestedWidth,
int requestedHeight,
int requestedFPS);
```

## Declaration

```csharp
public WebCamTexture(int requestedWidth,
int requestedHeight);
```

## Declaration

```csharp
public WebCamTexture(string deviceName);
```

## Declaration

```csharp
public WebCamTexture(string deviceName,
int requestedWidth,
int requestedHeight);
```

## Declaration

```csharp
public WebCamTexture(string deviceName,
int requestedWidth,
int requestedHeight,
int requestedFPS);
```

### Parameters

| Parameter | Description |
| --- | --- |
| deviceName | The name of the video input device to be used. |
| requestedWidth | The requested width of the texture. |
| requestedHeight | The requested height of the texture. |
| requestedFPS | The requested frame rate of the texture. |

### Description

Create a WebCamTexture.

Use [WebCamTexture.devices](WebCamTexture-devices.md) to get a list of the names of available camera devices. If no device name is supplied to the constructor or is passed as a null string, the first device found will be used.  
  
The requested width, height and framerate specified by the parameters may not be supported by the chosen camera. In such cases, the closest available values will be used.  
  
Call [Application.RequestUserAuthorization](Application.RequestUserAuthorization.md) before creating a
WebCamTexture.  
  
**Note:** If you want to use a WebCamTexture to play the camera stream from a device connected through Unity Remote, then you must initialize it through use of the constructor. It is not possible to change the device later using [WebCamTexture.deviceName](WebCamTexture-deviceName.md) from a regular device to a remote device and vice versa.  
  
**Note:** For camera devices of kind [WebCamKind.ColorAndDepth](WebCamKind.ColorAndDepth.md) (currently these are only dual back and true depth cameras on latest iOS devices), it is possible to create a WebCamTexture instance to receive depth data using [WebCamDevice.depthCameraName](WebCamDevice-depthCameraName.md) as the deviceName. This WebCamTexture always contains one channel and is in half-precision floating point format with distance values in meters.  
  
If required, it is also possible to create a second WebCamTexture instance using [WebCamDevice.name](WebCamDevice-name.md) as deviceName to receive color data. In this case, both color and depth data will be synchronized.  
  
Currently, iOS supports only limited combinations of color/depth data resolutions. **requestedWidth** and **requestedHeight** parameters are ignored, when creating WebCamTexture instances for ColorAndDepth devices. For iPhone 7+/8+ dual back cameras, the size of the WebCamTexture for color data is 1440x1080 and for iPhone X dual back and front true depth cameras, it is 1500x1126. The depth data resolution is always a maximum of 320x240 for iPhone 4+/8+/X dual back cameras and 640x480 for iPhone X front true depth cameras.
