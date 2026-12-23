---
unity_version: "6000.3"
documentation_set: "Manual"
source_html: "Manual/building-introduction.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/Manual/building-introduction.html"
source_sha256: 063faad91114a23508d7350a98c3abd186cfe05a5f95fbaea8810713e35623f5
---

# Introduction to building

When you create a build of your application, you create a Player. A Player is the platform-specific runtime application that Unity builds from your project. This is also known as a **project build**, which is the workflow of building a project from the Unity Editor into an application that runs on a target platform.

Building a Player for a target platform requires the platform-specific build support module for the target platform. You can [add build support for a target platform](https://docs.unity.com/en-us/hub/add-modules) when you [install Unity](GettingStartedInstallingUnity.md), or add it when you [create a Build Profile](create-build-profile.md).

Unity uses the scenes you define in the [Build Profiles](build-profiles.md) window or the [`BuildPipeline`](../ScriptReference/BuildPipeline.md) API to create a build of a Player. For more information, refer to [Manage scenes in a build](build-profile-scene-list.md).

## Create a build

The main way to create a build in Unity is through the **Build Profiles** window (menu: **File** > **Build Profiles**). [Create build profiles](create-build-profile.md) to save build settings specific to a target platform and to [distinguish between release and development builds](#build-modes). Use the **Scene List** globally or within a build profile to control what scenes your build includes. After you create and switch to your build profile, you can select a build option like **Build** or **Build and Run**. For more information about each build option, refer to [Build options](build-profiles-reference.md#build-options).

![Example of build profiles for different platforms in the Build Profiles window](../../uploads/Main/build-profiles-interface.png)


Example of build profiles for different platforms in the Build Profiles window

You can also build your application from the [command line](build-command-line.md) instead of from the Editor. To further customize the build process, you can [create a custom build script](build-script-build.md).

## Build modes

Unity has different build modes, as follows:

- **Release** build: Includes only what’s necessary to run the application. This is the default build type.
- **Development** build: Includes scripting debug symbols and the [Profiler](Profiler.md). You can enable development builds in the [Build Profiles](build-profiles.md) window, which allows you to set further options such as [deep profiling support](profiler-deep-profiling.md) and script debugging. You can also use the [`BuildOptions.Development`](../ScriptReference/BuildOptions.Development.md) property to set a development build.

Both build modes provide options to build different variations of the Player application for different hardware architectures and [scripting backends](scripting-backends.md). You can customize these variations through the [build settings](build-profiles-reference.md), [Player settings](class-PlayerSettings.md), or [command-line flags](EditorCommandLineArguments.md).

## Incremental build pipeline

Unity uses an incremental build pipeline that only rebuilds the parts of your application that have changed since the last build, which helps speed up development iteration time. This build process includes build steps such as content building, code compilation, data compression, and signing.

By default, Unity uses the incremental build pipeline for both [development and release builds](#build-modes). You can use the options in the **Build Profiles** window, or use the `BuildOptions.CleanBuildCache` API to create a non-incremental build, also known as a clean build. For more information, refer to [Creating clean builds](build-clean-build.md).

**Note**: [AssetBundles](AssetBundlesIntro.md) don’t use the incremental build pipeline and have separate mechanisms for caching and reusing the results from previous builds. For more information, refer to [Build assets into an AssetBundle](AssetBundles-Building.md).

## Separate build content

To reduce the initial size of your application and to increase the build speed of your Player, separate your build into a content build and a Player build. A content build includes assets in the application that aren’t required by the Player build. You can use [Addressables](https://docs.unity3d.com/Packages/com.unity.addressables@latest) with [AssetBundles](AssetBundlesIntro.md) to build your assets separately from your Player build. For more information about which method to choose for your application, refer to [Introduction to runtime asset management](assets-managing-introduction.md).

## Additional resources

- [Introduction to build profiles](build-profiles.md)
- [Create and manage build profiles](create-build-profile.md)
- [Build Profiles window reference](build-profiles-reference.md)
- [Player project settings reference](class-PlayerSettings.md)
- [Create a clean build](build-clean-build.md)
