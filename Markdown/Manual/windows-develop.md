---
unity_version: "6000.3"
documentation_set: "Manual"
source_html: "Manual/windows-develop.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/Manual/windows-develop.html"
source_sha256: d572d6abd8cc4b6f8e867724251539fe8616f251370e481f0da72837aaa3421c
---

# Develop for Windows

Generate Visual Studio projects, debug the Windows Player, and tune graphics performance on Windows.

Visual Studio generates projects for source-level debugging, the Windows debugging tools diagnose crashes, and the D3D12 API controls graphics performance. The integrity level the Player runs at also affects which files your application can access.

The following topics cover each of these areas.

| **Topic** | **Description** |
| --- | --- |
| **[Visual Studio project generation for Windows Standalone](VisualStudioprojectgenerationWindows.md)** | Generate and use Visual Studio projects for Windows Standalone builds. |
| **[Unity debugging guide for Windows](WindowsDebugging.md)** | Use Windows debugging tools to resolve errors and bugs in your Unity application or the Unity Editor. |
| **[Windows integrity control](WindowsLowIntegrity.md)** | Understand the effects of running the Windows Player at a low integrity level. |
| **[IL2CPP Scripting Backend](WindowsPlayerIL2CPPScriptingBackend.md)** | Use IL2CPP with the Windows Player and add compatible C++ source code plug-ins to your build. |
| **[Troubleshoot D3D12 GPU crashes on Windows](windows-troubleshoot-gpu-crash.md)** | Identify and fix D3D12 GPU crashes when you develop for Windows. |
| **[D3D12 API and graphics jobs mode configuration](d3d12-graphics-jobs-configuration.md)** | Configure D3D12 API usage and graphics jobs modes for specific Windows devices with a filtering asset. |

## Additional resources

- [Platform development](PlatformSpecific.md)
- [System requirements for Unity](system-requirements.md#desktop)
- [Windows requirements and compatibility](windows-requirements-and-compatibility.md)
- [Windows Player settings](playersettings-windows.md)
