---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LocationService-isEnabledByUser.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LocationService-isEnabledByUser.html"
source_sha256: 84a0ccaa5dfd6fcb1c896ae833f01b4b240dbb92f51fae517537f229d13f2a52
---

# [LocationService](LocationService.md).isEnabledByUser

## Declaration

```csharp
public bool isEnabledByUser;
```

### Description

Indicates whether the device allows the application to access the location service.

Check this property before you start location updates to
determine if the device has location services enabled and that the application has access to them.  
  
**Android**: The property returns false if the application has no permission to access location. If you start the location service updates, the user receives location permission request (unless already granted or permanently denied). Before starting the location service updates, you can query to check whether the application has location permission.  
  
**iOS**: The property returns false if the application has no permission to access location. If you start the location updates anyway, the device prompts the user with a confirmation panel asking whether to enable location services for the application. For more information, refer to [Apple's developer documentation](https://developer.apple.com/documentation/corelocation/cllocationmanager/locationservicesenabled()?language=objc).  
  
**WebGL**: The property is false until you start location updates. Once location updates start, it reflects the permissions granted by the user in the browser.
