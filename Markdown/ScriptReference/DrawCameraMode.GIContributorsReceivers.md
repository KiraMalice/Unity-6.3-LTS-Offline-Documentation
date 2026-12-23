---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/DrawCameraMode.GIContributorsReceivers.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/DrawCameraMode.GIContributorsReceivers.html"
source_sha256: f92002ca97598e918bb8720f7ddb9287f417d7ba868f73bb36650e08c0975a0b
---

# [DrawCameraMode](DrawCameraMode.md).GIContributorsReceivers

## Declaration

```csharp

```

### Description

Draw Mesh Renderers and Terrains in different colors to show their [StaticEditorFlags.ContributeGI](StaticEditorFlags.ContributeGI.md) / [ReceiveGI](ReceiveGI.md) properties. With default colors:   
  
Yellow means 'ContributeGI' is off.   
Blue means that 'ContributeGI' is on and the object receives GI from lightmaps. Additional resources: [ReceiveGI.Lightmaps](ReceiveGI.Lightmaps.md)   
Red means that 'ContributeGI' is on, but that the object receives GI from Light Probes instead. Additional resources: [ReceiveGI.LightProbes](ReceiveGI.LightProbes.md).  
  
All colors can be adjusted under Preferences > Colors.
