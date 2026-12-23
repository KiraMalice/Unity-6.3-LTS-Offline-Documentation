---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Build.NamedBuildTarget.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Build.NamedBuildTarget.html"
source_sha256: afda2ccd151ddf7ecf7f3fa898e5d27b3fb2daeb6f26d2cc97b086c5b2e73c8b
---

# NamedBuildTarget

struct in
UnityEditor.Build

## Declaration

```csharp

```

### Description

Identifies which platform's build settings an API applies to.

Use [BuildTarget](BuildTarget.md) to choose the platform output to build. Use [NamedBuildTarget](Build.NamedBuildTarget.md) to choose which platform's settings to read or change.

### Static Properties

| Property | Description |
| --- | --- |
| [Android](Build.NamedBuildTarget.Android.md) | Android. |
| [EmbeddedLinux](Build.NamedBuildTarget.EmbeddedLinux.md) | EmbeddedLinux. |
| [iOS](Build.NamedBuildTarget.iOS.md) | iOS. |
| [LinuxHeadlessSimulation](Build.NamedBuildTarget.LinuxHeadlessSimulation.md) | LinuxHeadlessSimulation. |
| [NintendoSwitch](Build.NamedBuildTarget.NintendoSwitch.md) | Nintendo Switch. |
| [NintendoSwitch2](Build.NamedBuildTarget.NintendoSwitch2.md) | Nintendo Switch 2. |
| [PS4](Build.NamedBuildTarget.PS4.md) | PS4. |
| [PS5](Build.NamedBuildTarget.PS5.md) | PS5. |
| [QNX](Build.NamedBuildTarget.QNX.md) | QNX. |
| [Server](Build.NamedBuildTarget.Server.md) | Server. |
| [Standalone](Build.NamedBuildTarget.Standalone.md) | Desktop Standalone. |
| [tvOS](Build.NamedBuildTarget.tvOS.md) | TvOS. |
| [Unknown](Build.NamedBuildTarget.Unknown.md) | An unknown or unspecified named build target, typically used as a placeholder. |
| [VisionOS](Build.NamedBuildTarget.VisionOS.md) | Apple visionOS. |
| [WebGL](Build.NamedBuildTarget.WebGL.md) | WebGL. |
| [WindowsStoreApps](Build.NamedBuildTarget.WindowsStoreApps.md) | Windows Store Apps. |
| [XboxOne](Build.NamedBuildTarget.XboxOne.md) | Xbox One. |

### Properties

| Property | Description |
| --- | --- |
| [TargetName](Build.NamedBuildTarget.TargetName.md) | Name of the build target. |

### Public Methods

| Method | Description |
| --- | --- |
| [ToBuildTargetGroup](Build.NamedBuildTarget.ToBuildTargetGroup.md) | Returns the appropriate BuildTargetGroup that corresponds to the specified NamedBuildTarget. |

### Static Methods

| Method | Description |
| --- | --- |
| [FromBuildTargetGroup](Build.NamedBuildTarget.FromBuildTargetGroup.md) | Returns the appropriate NamedBuildTarget that corresponds to the specified BuildTargetGroup. |
