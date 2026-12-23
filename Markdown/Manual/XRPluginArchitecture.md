---
unity_version: "6000.3"
documentation_set: "Manual"
source_html: "Manual/XRPluginArchitecture.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/Manual/XRPluginArchitecture.html"
source_sha256: 9a887daede596e22b3939f2b3ef531b3efbedb93a00c6b65fb42bb4c43176a05
---

# XR architecture

Unity supports XR development through its plug-in framework and a set of feature and tool packages. Go to the [**XR Plug-in Management**](xr-plugin-management.md) category in **Project Settings** to enable XR support in a Unity project and to choose the plug-ins for the XR platforms that your project supports. Use the [Unity Package Manager](class-PackageManager.md) to install the additional feature packages.

The following diagram illustrates the Unity XR plug-in framework structure and how it works with platform provider implementations:

![The Unity XR plug-in framework structure](../../uploads/Main/unity-xr-tech-stack.png)


The Unity XR plug-in framework structure

XR subsystems define a common interface for XR features. XR plug-ins implement these subsystem interfaces to provide data to the subsystem at runtime. Your XR application can access data for an XR feature through Unity Engine and package APIs. Please note that the diagram doesn’t show a comprehensive list of XR subsystems.

## XR provider plug-in framework

An XR provider plug-in is a Unity plug-in that supports one or more XR device platforms. For example, platform-specific vendor plug-ins include [Unity OpenXR: Meta](https://docs.unity3d.com/Packages/com.unity.xr.meta-openxr@latest/) (for Meta Quest devices), [Unity OpenXR: Android XR](https://docs.unity3d.com/Packages/com.unity.xr.androidxr-openxr@1.1/) (for Android XR devices), and the [Apple visionOS XR](https://docs.unity3d.com/Packages/com.unity.xr.visionos@3.2/) plug-in, which support their respective device ecosystems.

An XR provider plug-in implements one or more interfaces called subsystems. Typically, a provider plug-in uses the device platform’s system-level libraries to implement the Unity interfaces for its devices.

**Note on Input Architecture**: There’s a structural separation within the input tech stack. The Unity Engine team manages the higher-level cross-platform input tech stack (via the Unity Input System), while the XR platform plug-ins own the low-level, platform-specific input code for their respective devices.

Unity uses subsystem interfaces to communicate with providers for various platforms, powering the XR features of your application. Because of these interfaces, you can reuse the same feature code in your application across all XR devices that have a provider for that feature.

### Subsystems

XR subsystems give you access to XR features in your Unity app. Unity defines a common interface for XR subsystems so that all provider plug-ins implementing a feature generally work the same way in your app. Often you can change the active provider and rebuild your app to run on a different XR platform.

The Unity Engine defines a set of fundamental XR subsystems. Unity packages can provide additional subsystems. For example, the [XR Composition Layers](https://docs.unity3d.com/Packages/com.unity.xr.compositionlayers@2.6/) and [XR Hands](https://docs.unity3d.com/Packages/com.unity.xr.hands@1.7/) packages are core packages providing additional subsystem interfaces essential to XR workflows.

The subsystems defined in the Unity Engine include:

| Subsystem | Description |
| --- | --- |
| [`XRDisplaySubsystem`](../ScriptReference/XR.XRDisplaySubsystem.md) | Handles display functionalities, rendering, and managing device view configurations. |
| [`XRInputSubsystem`](../ScriptReference/XR.XRInputSubsystem.md) | Provides low-level access to device inputs and tracking data for headsets and controllers. |
| [`XRMeshSubsystem`](../ScriptReference/XR.XRMeshSubsystem.md) | Extracts and generates meshes representing the physical environment for augmented and mixed reality. |
