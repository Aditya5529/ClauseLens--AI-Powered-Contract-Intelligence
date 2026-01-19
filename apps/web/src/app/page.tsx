"use client";

import Link from "next/link";
import { useState } from "react";
import { Button } from "@/components/ui/button";
import { ArrowRight, ShieldCheck, Zap, Scale } from "lucide-react";
import { DemoModal } from "@/components/demo-modal";

export default function LandingPage() {
  const [isDemoOpen, setIsDemoOpen] = useState(false);

  return (
    <div className="flex min-h-screen flex-col bg-background text-foreground">
      <header className="container mx-auto flex h-16 items-center justify-between px-4 sm:px-6 lg:px-8">
        <div className="flex items-center gap-2">
          <ShieldCheck className="h-6 w-6 text-primary" />
          <span className="text-xl font-bold tracking-tight">ClauseLens</span>
        </div>
        <nav className="flex gap-4">
          <Button variant="ghost" asChild>
            <Link href="/login">Login</Link>
          </Button>
          <Button asChild>
            <Link href="/analyze">Get Started</Link>
          </Button>
        </nav>
      </header>

      <main className="flex-1">
        <section className="container mx-auto grid items-center gap-8 py-24 md:grid-cols-2 md:py-32 px-4 sm:px-6 lg:px-8">
          <div className="space-y-6">
            <h1 className="text-4xl font-extrabold tracking-tight sm:text-5xl md:text-6xl text-balance">
              AI-Powered <span className="text-primary">Contract Intelligence</span>
            </h1>
            <p className="max-w-[600px] text-lg text-muted-foreground md:text-xl text-balance">
              Instantly analyze contracts for risks, extracting obligations, and generating negotiation strategies. Secure, fast, and agentic.
            </p>
            <div className="flex gap-4">
              <Button size="lg" asChild className="gap-2">
                <Link href="/analyze">
                  Analyze Contract <ArrowRight className="h-4 w-4" />
                </Link>
              </Button>
              <Button size="lg" variant="outline" onClick={() => setIsDemoOpen(true)}>
                View Demo
              </Button>
            </div>
          </div>
          <div className="relative mx-auto aspect-square w-full max-w-[500px] overflow-hidden rounded-xl bg-muted/50 p-4 shadow-2xl ring-1 ring-border">
            <div className="absolute inset-0 bg-gradient-to-br from-primary/10 via-transparent to-transparent" />
            <div className="flex h-full flex-col justify-center items-center text-muted-foreground">
              {/* Placeholder for Hero Image or Animation */}
              <Scale className="h-24 w-24 opacity-20" />
              <p className="mt-4 text-sm font-medium">Visual Analysis Preview</p>
            </div>
          </div>
        </section>

        <DemoModal open={isDemoOpen} onOpenChange={setIsDemoOpen} />

        <section className="bg-muted/30 py-24">
          <div className="container mx-auto px-4 sm:px-6 lg:px-8">
            <div className="grid gap-8 md:grid-cols-3">
              <FeatureCard
                icon={<Zap className="h-6 w-6 text-yellow-500" />}
                title="Instant Analysis"
                description="Get a comprehensive breakdown of risks and obligations in seconds, not hours."
              />
              <FeatureCard
                icon={<ShieldCheck className="h-6 w-6 text-blue-500" />}
                title="Risk Detection"
                description="Identify specialized risks including Liability, IP, and Termination clauses."
              />
              <FeatureCard
                icon={<Scale className="h-6 w-6 text-green-500" />}
                title="Negotiation Pack"
                description="Auto-generated negotiation strategies with Ask, Fallback, and Walk-away points."
              />
            </div>
          </div>
        </section>
      </main>

      <footer className="border-t py-8 text-center text-sm text-muted-foreground">
        <p>© 2025 ClauseLens. All rights reserved.</p>
      </footer>
    </div>
  );
}

function FeatureCard({ icon, title, description }: { icon: React.ReactNode, title: string, description: string }) {
  return (
    <div className="flex flex-col gap-2 rounded-lg border bg-card p-6 shadow-sm transition-shadow hover:shadow-md">
      <div className="mb-2 inline-flex h-10 w-10 items-center justify-center rounded-full bg-primary/10">
        {icon}
      </div>
      <h3 className="text-lg font-semibold">{title}</h3>
      <p className="text-muted-foreground">{description}</p>
    </div>
  )
}
