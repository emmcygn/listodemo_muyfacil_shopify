import { useState, useEffect } from "react";

/**
 * Hook to read tool data from OpenAI Apps SDK
 * 
 * The widget receives data via:
 * 1. window.openai.toolOutput (initial load)
 * 2. openai:set_globals event (updates)
 */
export function useToolOutput() {
  const [data, setData] = useState<any>(null);

  useEffect(() => {
    // Function to extract products from various data shapes
    const extractProducts = (source: any) => {
      if (!source) return null;
      if (source.products) return source.products;
      if (source.structuredContent?.products) return source.structuredContent.products;
      return null;
    };

    // Initial load from window.openai.toolOutput
    try {
      const openai = (window as any).openai;
      const toolOutput = openai?.toolOutput;
      
      console.log("[Widget] Initial toolOutput:", toolOutput);
      
      const products = extractProducts(toolOutput);
      if (products) {
        console.log("[Widget] Found products:", products.length);
        setData({ products });
      } else {
        console.log("[Widget] No products in initial toolOutput");
      }
    } catch (err) {
      console.error("[Widget] Error reading initial toolOutput:", err);
    }

    // Listen for openai:set_globals event (as shown in official example)
    const handleSetGlobals = (event: CustomEvent) => {
      try {
        console.log("[Widget] Received openai:set_globals event");
        const globals = event.detail?.globals;
        const toolOutput = globals?.toolOutput;
        
        const products = extractProducts(toolOutput);
        if (products) {
          console.log("[Widget] Updated products from event:", products.length);
          setData({ products });
        }
      } catch (err) {
        console.error("[Widget] Error handling set_globals:", err);
      }
    };

    window.addEventListener("openai:set_globals", handleSetGlobals as EventListener, { passive: true });

    return () => {
      window.removeEventListener("openai:set_globals", handleSetGlobals as EventListener);
    };
  }, []);

  return data;
}
