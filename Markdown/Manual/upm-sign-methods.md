---
unity_version: "6000.3"
documentation_set: "Manual"
source_html: "Manual/upm-sign-methods.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/Manual/upm-sign-methods.html"
source_sha256: e0b79fdb57ac34761e0bc63fb910ef2dfd7087b20e54adf66ee797af615139b6
---

# Methods for signing packages

Choose from multiple methods to sign packages that you create.

When you sign a package, you must associate it with one of your organizations, so package consumers can quickly determine who created and owns it.

The only packages you can sign are packages that have the **Custom** or **Local** label in the Package Manager window:

- A **Custom** label appears on packages you’re developing or customizing in the `Packages` folder of your project.
- A **Local** label appears on packages you installed with the Package Manager’s [Install package from disk](upm-ui-local.md) method, or package folders you [reference as dependencies](upm-localpath.md) in your [project manifest file](upm-manifestPrj.md).

Each method creates a signed tarball (`.tgz`) ready for distribution and compatible with Unity’s [package signature](upm-signature.md) ecosystem.

| **Method** | **Description** |
| --- | --- |
| [Unity Package Manager window](upm-sign-ui.md) | Sign and export with a visual interface directly in the Unity Editor. Ideal for one-off exports that don’t need automation. |
| [Unity Editor CLI](upm-sign-editor-cli.md) | Scriptable signing that runs inside the Unity Editor in batch mode. Ideal for continuous integration or continuous delivery (CI/CD) pipelines that already use Editor command-line arguments for building or testing. |
| [Unity Package Manager CLI](upm-cli.md) | Lightweight standalone tool that doesn’t require a Unity Editor installation. Uses service account credentials instead of personal credentials. Ideal for CI/CD pipelines and secure automated environments. |
| [Scripting API](upm-sign-api.md) | Sign packages using C# scripts that run inside the Unity Editor. Ideal for custom Editor tools or workflows that already process or publish packages with scripts. |

## Additional resources

- [Package signatures](upm-signature-lp.md)
- [Package creation](cus-pkg-lp.md)
