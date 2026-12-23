---
unity_version: "6000.3"
documentation_set: "Manual"
source_html: "Manual/dedicated-server-build.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/Manual/dedicated-server-build.html"
source_sha256: 77fc93b78b1774b8d1c57707d1f4b68fddf9433b419c6d0d39d3ce5cb40bbc5d
---

# Build your application for Dedicated Server

A Dedicated Server build is a headless executable with no graphical interface. Create a build for the Dedicated Server platform optimized for server applications.

You can create a Dedicated Server build in either of the following ways:

- [Create a build in the Unity Editor](#unity-editor)
- [Create a build using a script](#scripting)
- [Create a build using the command line](#command-line)

## Create a build in the Unity Editor

To create a Dedicated Server build in the Unity Editor, use the following steps:

1. In the Unity Editor, open the **Build Profiles** window (menu: **File** > **Build Profiles**).
2. Select **Add Build Profile** to open the **Platform Browser** window.
3. Select the server platform from the available options. For example, select **Linux Server** to build a Linux server.
4. If the server platform isn’t available, select **Install with Unity Hub** and follow the installation instructions. For information on how to install modules, refer to [Add modules](https://docs.unity.com/hub/add-modules.html).
5. Select **Switch Profile** to set the new build profile as the active profile.
6. Click **Build**.

**Tip**: You can further configure the Dedicated Server build in the [Player settings](dedicated-server-player-settings.md).

## Create a build using a script

To create a Dedicated Server build using a script:

Set `buildPlayerOptions.subtarget` to `(int)StandaloneBuildSubtarget.Server`. Note that `subtarget` requires an integer value.

```
buildPlayerOptions.target = BuildTarget.StandaloneWindows;
// SubTarget expects an integer.
buildPlayerOptions.subtarget = (int)StandaloneBuildSubtarget.Server;
```

Unity defines the `UNITY_SERVER` scripting symbol when you build for the Dedicated Server platform. You can use this symbol in your scripts to compile code for the server. For more information, refer to [Scripting symbol reference](scripting-symbol-reference.md).

## Create a build using the command line

To create a Dedicated Server build through the command line:

Use the `-standaloneBuildSubtarget Server` [argument](CommandLineArguments.md) along with your target platform.

```
-buildTarget Linux64 -standaloneBuildSubtarget Server
```

To interact with and configure your server application at runtime, use the [Unity Player command line arguments](PlayerCommandLineArguments.md) and the [DedicatedServer.Arguments API](../ScriptReference/DedicatedServer.Arguments.md).

## Code sign macOS Dedicated Server builds

Dedicated Server builds that aren’t code signed might display security warnings when deployed on macOS systems. To avoid such warnings, make sure you code sign the build before distribution. For more information, refer to the documentation on [Code sign and notarize your macOS application](macos-building-notarization.md).

## Additional resources

- [Dedicated Server Player Settings reference](dedicated-server-player-settings.md)
- [Build Profiles](BuildSettings.md)
- [macOS build settings reference](macosbuildsettings.md)
- [Windows build settings reference](WindowsStandaloneBinaries.md)
- [Linux build settings reference](Buildsettings-linux.md)
- [Create scripts](creating-scripts.md)
- [Scripting symbol reference](scripting-symbol-reference.md)
