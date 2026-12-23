---
unity_version: "6000.3"
documentation_set: "Manual"
source_html: "Manual/VisualStudioprojectgenerationWindows-task.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/Manual/VisualStudioprojectgenerationWindows-task.html"
source_sha256: 84189d48dfe67a60dffc4da3b2053dc00da82309f54f005b85d59ec916be8729
---

# Generate a Visual Studio Solution for Windows

Follow these instructions to create a Visual Studio solution for Windows from Unity.

The **Create Visual Studio Solution** Build Setting makes Unity generate a Visual Studio [solution](https://docs.microsoft.com/en-us/visualstudio/ide/solutions-and-projects-in-visual-studio?view=vs-2019#solutions) instead of building a Player.

## Prerequisites

- You must use the Windows build target.
- If you use the [IL2CPP](scripting-backends-il2cpp.md) scripting back-end, you must build on a Windows machine.

## Generate the solution

**Warning:** Make sure you save and back up any changes you make in Visual Studio before you rebuild your Unity project. Unity overwrites unsaved changes during the build process, except for the `AppxManifest.xml` file.

To create a Visual Studio Solution:

1. Go to **File** > **Build Profiles**.
2. From the list of platforms in the **Platforms** panel, select **Windows** or [create a build profile](create-build-profile.md) for the **Windows** platform.
3. In the **Platform Settings (Windows)** section, enable **Create Visual Studio Solution**.
4. Select **Build** to generate the solution.

By default, Unity stores the Visual Studio solution file you generate in the same directory as your built project.

For information about the projects included in your generated solution and the available build configurations, refer to [Visual Studio solution contents and configurations for Windows](VisualStudioprojectgenerationWindows-concept.md).

## Additional resources

- [Unity debugging guide for Windows](WindowsDebugging.md)
- [Windows integrity control](WindowsLowIntegrity.md)
- [IL2CPP Scripting Backend](WindowsPlayerIL2CPPScriptingBackend.md)
- [Optimize performance using DirectStorage on Windows](windows-directstorage)
- [Troubleshoot D3D12 GPU crashes on Windows](windows-troubleshoot-gpu-crash.md)
