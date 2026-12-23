---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/DeviceSimulation.DeviceSimulatorPlugin.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/DeviceSimulation.DeviceSimulatorPlugin.html"
source_sha256: 2a6a3752b4539f3d6d4375f52084f8fa8d5e35221597493909a37adae0921990
---

# DeviceSimulatorPlugin

class in
UnityEditor.DeviceSimulation

## Declaration

```csharp

```

### Description

Extend this class to create a Device Simulator plug-in.

Extend this class to create a Device Simulator plug-in. A plug-in lets you control custom simulation parameters from a UI inside the Control Panel of a Device Simulator window. Unity creates, destroys, and serializes a plug-in together with the Device Simulator window the plug-in is active in.

### Properties

| Property | Description |
| --- | --- |
| [deviceSimulator](DeviceSimulation.DeviceSimulatorPlugin-deviceSimulator.md) | Device Simulator in which this plug-in is instantiated. |
| [title](DeviceSimulation.DeviceSimulatorPlugin-title.md) | Title for the plug-in UI. |

### Public Methods

| Method | Description |
| --- | --- |
| [OnCreate](DeviceSimulation.DeviceSimulatorPlugin.OnCreate.md) | Called when Unity creates the Device Simulator window. |
| [OnCreateUI](DeviceSimulation.DeviceSimulatorPlugin.OnCreateUI.md) | The VisualElement that this method returns is embedded in the Device Simulator window. If the method returns null, plug-in UI is not embedded. |
| [OnDestroy](DeviceSimulation.DeviceSimulatorPlugin.OnDestroy.md) | Called when Device Simulator window is destroyed. |
