---
unity_version: "6000.3"
documentation_set: "Manual"
source_html: "Manual/cus-pkg-lp.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/Manual/cus-pkg-lp.html"
source_sha256: 3c980c32f5a6c76d6803ac99b1f7d606eaa9d7a459090665302535ecf499c826
---

# Package creation

Create packages that deliver Unity Editor or runtime tools to support game development workflows.

This information focuses on creating Unity Package Manager (UPM) packages. UPM packages typically include functional content, such as custom Editor windows, runtime tools, or utilities designed for use during development, rather than content-only assets like models or textures. These tools are often designed to streamline workflows for game designers, developers, or technical artists within a Unity project.

UPM packages offer modularity, versioning, and reuse across projects. UPM packages support a wide range of content, including C# scripts, managed assemblies, and built-in plug-ins. While the primary purpose is tool delivery, packages can also include supporting assets like animations, textures, audio clips, or models when necessary.

For more information about the differences between UPM packages and asset packages (`.unitypackage` format), refer to [package types](upm-package-types.md). If you want to create an asset package rather than a UPM package, refer to [create and export asset packages](AssetPackagesCreate.md).

| **Topic** | **Description** |
| --- | --- |
| [Get started with package creation](cus-pkg-intro.md) | Get a high-level overview of creating UPM packages. |
| [Comparison of package creation locations](cus-location.md) | Choose whether to create your package inside or outside of the project’s `Packages` folder. |
| [Package development workflow](cus-pkg-development.md) | Develop your package by supplying the required and recommended components. |

## Additional resources

- [Package types](upm-package-types.md)
- [Create and export asset packages](AssetPackagesCreate.md)
