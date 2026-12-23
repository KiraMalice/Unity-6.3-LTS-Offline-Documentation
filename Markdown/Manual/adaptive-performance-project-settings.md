---
unity_version: "6000.3"
documentation_set: "Manual"
source_html: "Manual/adaptive-performance-project-settings.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/Manual/adaptive-performance-project-settings.html"
source_sha256: 439605f5ef4d595c2738d16eae893fc8bdb33421735f40ad32415ac6004c2fbe
---

# Adaptive Performance project settings reference

Adaptive Performance adjusts your application quality at runtime based on the thermal and power state of the device. It’s built into the Unity Editor and doesn’t require package installation before accessing these settings.

Use these settings to enable Adaptive Performance and select a provider for each installed platform.

To access the **Adaptive Performance** settings, go to **Edit** > **Project Settings** > **Adaptive Performance**.

These settings apply to your entire project. To override them for a specific build, refer to [Set up Adaptive Performance](adaptive-performance/initial-setup.md).

## Adaptive Performance settings

The **Adaptive Performance** category contains the following property.

| **Property** | **Description** |
| --- | --- |
| **Enable Adaptive Performance** | Enables Adaptive Performance for your project, so you can select and configure providers for each platform you support. Unity disables this property by default.   **Notes**:  - Adaptive Performance requires precise frame time information to work correctly. Frame timing is always active in development builds and the Unity Editor, but for release builds, you must enable **Frame Timing Stats** in **Player Settings > Other Settings > Rendering**. For more information, refer to [Enable frame timing statistics](frame-timing-manager-enable.md) - On iOS, tvOS, and visionOS platforms, Unity prompts you to disable **Adjust iOS FPS based on thermal state**. |

When you enable this setting, Unity adds the built-in Adaptive Performance module package to your project and reloads the domain. The settings are unavailable and you can’t enter Play mode until this process finishes.

Unity also adds the **Basic** and **Simulator** subcategories under **Adaptive Performance** in the Project Settings category list. Select a subcategory to view and configure that provider’s settings. For more information, refer to [Adaptive Performance provider settings reference](adaptive-performance/provider-settings-reference.md).

## Settings for installed platforms

Each installed platform has separate Adaptive Performance settings. These properties are available only when you enable Adaptive Performance. Select the tab for a platform to configure the following properties.

| **Property** | **Description** |
| --- | --- |
| **Initialize Adaptive Performance on Startup** | Initializes Adaptive Performance automatically when the application starts on this platform. Unity enables this property by default. |
| **Providers** | Lists the Adaptive Performance providers available for this platform. When you select a provider, Unity installs that provider’s package if it isn’t already installed, enables the provider for this platform, and adds it as a subcategory under **Adaptive Performance** in the Project Settings category list. If you disable a provider, Unity doesn’t uninstall its package. Use the **Package Manager** window to remove it.   **Note**: **Basic** and **Simulator** are built-in providers and don’t have associated packages. Unity doesn’t install or remove any packages when you enable or disable these providers. |

## Additional resources

- [Adaptive Performance](adaptive-performance/adaptive-performance.md)
- [Set up Adaptive Performance](adaptive-performance/initial-setup.md)
- [Providers](adaptive-performance/providers.md)
- [Basic provider](adaptive-performance/basic-provider.md)
- [Adaptive Performance provider settings reference](adaptive-performance/provider-settings-reference.md)
