---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SpeedTreeImporter-scaleFactor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SpeedTreeImporter-scaleFactor.html"
source_sha256: 0a639a4d7ff5209b8e9ce7934f8924e9b0d72602f7c3dfab864967030883002f
---

# [SpeedTreeImporter](SpeedTreeImporter.md).scaleFactor

[Switch to Manual](../Manual/class-SpeedTreeImporter.md "Go to SpeedTreeImporter Component in the Manual")

## Declaration

```csharp
public float scaleFactor;
```

### Description

How much to scale the tree model compared to what is in the imported SpeedTree model file.

In the Unity Editor, the SpeedTreeImporter provides a dropdown with the following unit conversion options, which drive the `scaleFactor` value:  
  
`0` - LeaveAsIs : 1.0   
`1` - FeetToMeters : 0.3048   
`2` - CentimetersToMeters : 0.01   
`3` - InchesToMeters : 0.0254   
`4` - CustomConversion : user specified value  
  
  
By default, the SpeedTree Modeler exports units in feet. Because Unity's default units are meters, the default value for `scaleFactor` is set to `0.3048`.
