// Memory guard. macOS doesn't enforce ulimit -v, so a thread reads the process's own footprint (compressed and swapped memory
// included, as `footprint -p` reports it) ten times a second and ends the run with an error above MEMGB (default 1.5, never above 2).
#pragma once
#include <libproc.h>
#include <unistd.h>
#include <pthread.h>
#include <cstdio>
#include <cstdlib>
static double footprintGB(){rusage_info_v2 r;if(proc_pid_rusage(getpid(),RUSAGE_INFO_V2,(rusage_info_t*)&r))return 1e9;return r.ri_phys_footprint/1073741824.0;}
static double memlimit(){double g=getenv("MEMGB")?atof(getenv("MEMGB")):1.5;return g>2||g<=0?2:g;}
static void*guardloop(void*){double lim=memlimit();for(;;){double g=footprintGB();if(g>lim){char b[160];int n=snprintf(b,160,"\nSTOPPED: memory %.2f GB is over the limit of %.2f GB. This run is NOT finished.\n",g,lim);write(1,b,n);write(2,b,n);_exit(7);}usleep(100000);}}
static struct Guard{Guard(){pthread_t t;if(pthread_create(&t,0,guardloop,0)){fputs("no memory guard\n",stderr);_exit(8);}pthread_detach(t);}}guard_;
