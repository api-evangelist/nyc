// Command nyc-line runs the NYC API line (api.nyc.apievangelist.com). It carries exactly the
// modules line.yaml declares: the imports below are the declaration, in code.
package main

import (
	_ "embed"
	"fmt"
	"log"
	"net/http"
	"os"
	"regexp"

	line "github.com/api-commons/line-go"
	_ "github.com/api-commons/line-go/modules/auth"
	_ "github.com/api-commons/line-go/modules/cors"
	_ "github.com/api-commons/line-go/modules/meter"
	_ "github.com/api-commons/line-go/modules/ratelimit" // implied by auth.apiKey plan limits
	_ "github.com/api-commons/line-go/modules/routes"
	_ "github.com/api-commons/line-go/modules/telemetry"
	_ "github.com/api-commons/line-go/modules/timeouts"
)

//go:embed line.yaml
var config string

// Every served route with its operationId (scripts/build-line-openapi.py), for routes.
//
//go:embed openapi.json
var openapi []byte

func main() {
	if o, err := os.CreateTemp("", "openapi-*.json"); err != nil {
		log.Fatal(err)
	} else {
		o.Write(openapi)
		o.Close()
		os.Setenv("LINE_OPENAPI", "file://"+o.Name())
	}
	missing := ""
	filled := regexp.MustCompile(`\$\{([A-Z_]+)\}`).ReplaceAllStringFunc(config, func(m string) string {
		v := os.Getenv(m[2 : len(m)-1])
		if v == "" {
			missing += " " + m
		}
		return v
	})
	if missing != "" {
		log.Fatalf("nyc-line: refusing to start: unset%s", missing)
	}
	f, err := os.CreateTemp("", "line-*.yaml")
	if err == nil {
		_, err = f.WriteString(filled)
		f.Close()
	}
	if err != nil {
		log.Fatal(err)
	}
	if len(os.Args) > 1 && os.Args[1] == "check" {
		if issues := line.Check(f.Name()); issues != nil {
			fmt.Println(issues.Error())
			os.Exit(1)
		}
		fmt.Println("this line would start")
		return
	}
	c, err := line.Load(f.Name())
	if err != nil {
		log.Fatalf("nyc-line: refusing to start: %v", err)
	}
	h, opts, err := line.Start(c)
	if err != nil {
		log.Fatalf("nyc-line: refusing to start: %v", err)
	}
	log.Printf("nyc-line: %s → %s, modules %v", c.Listen, c.Upstream, line.ProvidedModules())
	log.Fatal((&http.Server{Addr: c.Listen, Handler: h, IdleTimeout: opts.IdleTimeout}).ListenAndServe())
}
