#!/usr/bin/env node

import fs from "node:fs"
import path from "node:path"
import YAML from "yaml"
import { installPlugins, parsePluginSource } from "./gitLoader.js"

async function main() {
  const configPath = path.join(process.cwd(), "quartz.config.yaml")

  if (!fs.existsSync(configPath)) {
    throw new Error("quartz.config.yaml introuvable")
  }

  const raw = fs.readFileSync(configPath, "utf8")
  const config = YAML.parse(raw)

  const plugins = (config.plugins ?? []).filter(
    (plugin: any) => plugin.enabled !== false,
  )

  if (plugins.length === 0) {
    console.log("No external plugins to install.")
    return
  }

  console.log(`Installing ${plugins.length} plugin(s) from Git...`)

  const specs = plugins.map((plugin: any) =>
    parsePluginSource(plugin.source),
  )

  console.log("Plugins à installer :")
  specs.forEach((spec: any, index: number) => {
    console.log(`${index + 1}.`, spec)
  })

  const installed = await installPlugins(specs, { verbose: true })

  if (installed.size !== specs.length) {
    throw new Error(
      `Only ${installed.size}/${specs.length} plugins installed successfully.`,
    )
  }

  console.log("✓ All plugins installed successfully")
}

main().catch((err) => {
  console.error("Failed to install plugins:", err)
  process.exit(1)
})


// #!/usr/bin/env node
// import { installPlugins, parsePluginSource } from "./gitLoader.js"
// import config from "../../../quartz.js"

// async function main() {
//   const quartzConfig: any = config
//   const externalPlugins = quartzConfig.externalPlugins || []

//   if (externalPlugins.length === 0) {
//     console.log("No external plugins to install.")
//     return
//   }

//   console.log(`Installing ${externalPlugins.length} plugin(s) from Git...`)

//   const specs = externalPlugins.map((source: string) => parsePluginSource(source))
//   const installed = await installPlugins(specs, { verbose: true })

//   if (installed.size === externalPlugins.length) {
//     console.log("✓ All plugins installed successfully")
//   } else {
//     console.error(`✗ Only ${installed.size}/${externalPlugins.length} plugins installed`)
//     process.exit(1)
//   }
// }

// main().catch((err) => {
//   console.error("Failed to install plugins:", err)
//   process.exit(1)
// })
