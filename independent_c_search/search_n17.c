// Symmetric-core + asymmetric-completion search for no-5-cospherical/coplanar
// sets in {0..16}^3.  Exact int64 arithmetic throughout.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>

typedef long long ll;
#define MAXP 100
#define NCAND 2500

static int nc = 0;
static int ox[NCAND], oy[NCAND], oz[NCAND], osh[NCAND];
static int shellmode = 1;
static double tlimit = 240.0;

static unsigned long long rng = 88172645463325252ULL;
static unsigned long long xr(void){ rng^=rng<<13; rng^=rng>>7; rng^=rng<<17; return rng; }
static int ri(int n){ return (int)(xr() % (unsigned)n); }

static int curp[60]; static int ncur = 0;
static unsigned char pairused[NCAND];
static int shellcnt[200];
static ll L[MAXP][4];

static ll D[MAXP][4];
static ll M[MAXP][MAXP][6];
static ll W[MAXP][6];

static double now(void){ struct timespec ts; clock_gettime(CLOCK_MONOTONIC,&ts); return ts.tv_sec+1e-9*ts.tv_nsec; }
static void mklift(ll o[4], int x,int y,int z){ o[0]=x;o[1]=y;o[2]=z;o[3]=(ll)(x*x+y*y+z*z); }

// direct 4x4 det for self-test
static ll det4d(ll m[4][4]){
    ll s=0; int perm[4]={0,1,2,3};
    // cofactor along row 0
    for(int c=0;c<4;c++){
        ll sub[3][3]; int cc=0;
        for(int j=0;j<4;j++){ if(j==c) continue; for(int i=0;i<3;i++) sub[i][cc]=m[i+1][j]; cc++; }
        ll d3 = sub[0][0]*(sub[1][1]*sub[2][2]-sub[1][2]*sub[2][1])
              - sub[0][1]*(sub[1][0]*sub[2][2]-sub[1][2]*sub[2][0])
              + sub[0][2]*(sub[1][0]*sub[2][1]-sub[1][1]*sub[2][0]);
        s += (c%2==0? 1:-1) * m[0][c]*d3;
    }
    (void)perm; return s;
}
static void pairmin(ll *u, ll *v, ll *m){
    m[0]=u[0]*v[1]-u[1]*v[0]; m[1]=u[0]*v[2]-u[2]*v[0]; m[2]=u[0]*v[3]-u[3]*v[0];
    m[3]=u[1]*v[2]-u[2]*v[1]; m[4]=u[1]*v[3]-u[3]*v[1]; m[5]=u[2]*v[3]-u[3]*v[2];
}
static ll lap(ll *m, ll *n){ return m[0]*n[5]-m[1]*n[4]+m[2]*n[3]+m[3]*n[2]-m[4]*n[1]+m[5]*n[0]; }

static int check_point(ll q[4], int npts){
    int i,j,k,l,a;
    for(i=0;i<npts;i++) for(a=0;a<4;a++) D[i][a]=L[i][a]-q[a];
    for(i=0;i<npts;i++) for(j=i+1;j<npts;j++) pairmin(D[i],D[j],M[i][j]);
    for(i=0;i<npts;i++)for(j=i+1;j<npts;j++){
        ll *m=M[i][j];
        for(k=j+1;k<npts;k++)for(l=k+1;l<npts;l++)
            if(lap(m,M[k][l])==0) return 0;
    }
    return 1;
}
// requires D,M valid relative to q (call right after check_point(q,...))
static int check_pair_extra(ll q2[4], ll q[4], int npts){
    int i,j,k,a; ll dq2[4];
    for(a=0;a<4;a++) dq2[a]=q2[a]-q[a];
    for(i=0;i<npts;i++) pairmin(dq2, D[i], W[i]);
    for(i=0;i<npts;i++){ ll *w=W[i];
        for(j=i+1;j<npts;j++)for(k=j+1;k<npts;k++)
            if(lap(w,M[j][k])==0) return 0;
    }
    return 1;
}

static int feasible(int ci){
    if(pairused[ci]) return 0;
    if(shellmode && shellcnt[osh[ci]]) return 0;
    ll a0=ox[ci],a1=oy[ci],a2=oz[ci];
    int t,t2;
    for(t=0;t<ncur;t++){
        int d=curp[t]; ll b0=ox[d],b1=oy[d],b2=oz[d];
        if(a1*b2-a2*b1==0 && a2*b0-a0*b2==0 && a0*b1-a1*b0==0) return 0;
    }
    for(t=0;t<ncur;t++)for(t2=t+1;t2<ncur;t2++){
        int d=curp[t], e=curp[t2];
        ll dd = a0*((ll)oy[d]*oz[e]-(ll)oz[d]*oy[e])
              - a1*((ll)ox[d]*oz[e]-(ll)oz[d]*ox[e])
              + a2*((ll)ox[d]*oy[e]-(ll)oy[d]*ox[e]);
        if(dd==0) return 0;
    }
    ll q[4],q2[4];
    mklift(q, 8+ox[ci],8+oy[ci],8+oz[ci]);
    mklift(q2,8-ox[ci],8-oy[ci],8-oz[ci]);
    int npts=2*ncur;
    if(!check_point(q,npts)) return 0;
    if(!check_pair_extra(q2,q,npts)) return 0;
    return 1;
}

static void add_pair(int ci){
    curp[ncur]=ci; pairused[ci]=1; shellcnt[osh[ci]]++;
    mklift(L[2*ncur], 8+ox[ci],8+oy[ci],8+oz[ci]);
    mklift(L[2*ncur+1],8-ox[ci],8-oy[ci],8-oz[ci]);
    ncur++;
}
static void remove_pair(int idx){
    int ci=curp[idx]; pairused[ci]=0; shellcnt[osh[ci]]--;
    ncur--;
    if(idx!=ncur){
        curp[idx]=curp[ncur];
        memcpy(L[2*idx],L[2*ncur],sizeof(ll)*4);
        memcpy(L[2*idx+1],L[2*ncur+1],sizeof(ll)*4);
    }
}

static int order_[NCAND];
static void greedy_fill(void){
    int i;
    for(i=0;i<nc;i++) order_[i]=i;
    for(i=nc-1;i>0;i--){ int j=ri(i+1); int t=order_[i];order_[i]=order_[j];order_[j]=t; }
    for(i=0;i<nc;i++) if(feasible(order_[i])) add_pair(order_[i]);
}

static void report_set(const char*tag,int npts){
    printf("%s %d :",tag,npts);
    for(int i=0;i<npts;i++) printf(" %lld,%lld,%lld",L[i][0],L[i][1],L[i][2]);
    printf("\n"); fflush(stdout);
}

// greedily add asymmetric single points; returns final npts (>= 2*ncur)
static int cellord[4913];
static int asym_complete(void){
    int npts=2*ncur, i;
    for(i=0;i<4913;i++) cellord[i]=i;
    for(i=4912;i>0;i--){ int j=ri(i+1); int t=cellord[i];cellord[i]=cellord[j];cellord[j]=t; }
    for(i=0;i<4913;i++){
        int c=cellord[i]; int x=c/289, y=(c/17)%17, z=c%17;
        int inS=0;
        for(int t=0;t<npts;t++) if(L[t][0]==x&&L[t][1]==y&&L[t][2]==z){inS=1;break;}
        if(inS) continue;
        ll q[4]; mklift(q,x,y,z);
        if(check_point(q,npts)){ memcpy(L[npts],q,sizeof(ll)*4); npts++; }
    }
    return npts;
}

int main(int argc,char**argv){
    unsigned long long seed = argc>1? strtoull(argv[1],0,10):1;
    shellmode = argc>2? atoi(argv[2]):1;
    tlimit = argc>3? atof(argv[3]):240.0;
    rng ^= seed*2654435761ULL + 12345; xr();xr();xr();
    // self-test laplace det vs direct
    for(int t=0;t<2000;t++){
        ll m[4][4], pm1[6], pm2[6];
        for(int i=0;i<4;i++)for(int j=0;j<4;j++) m[i][j]=(ll)(xr()%2001)-1000;
        pairmin(m[0],m[1],pm1); pairmin(m[2],m[3],pm2);
        if(lap(pm1,pm2)!=det4d(m)){ printf("SELFTEST FAIL\n"); return 1; }
    }
    for(int a=-8;a<=8;a++)for(int b=-8;b<=8;b++)for(int c=-8;c<=8;c++){
        if(a==0&&b==0&&c==0) continue;
        if(!(a>0 || (a==0&&b>0) || (a==0&&b==0&&c>0))) continue;
        ox[nc]=a; oy[nc]=b; oz[nc]=c; osh[nc]=a*a+b*b+c*c; nc++;
    }
    double t0=now();
    static int bestp[60]; int bestn=0, besttotal=0; long iter=0;
    greedy_fill(); bestn=ncur; memcpy(bestp,curp,sizeof(int)*ncur);
    while(now()-t0 < tlimit){
        iter++;
        int r = (ri(10)==0)? 4+ri(2) : 1+ri(3);
        for(int i=0;i<r && ncur>0;i++) remove_pair(ri(ncur));
        greedy_fill();
        if(ncur>=bestn){
            int rep = ncur>bestn;
            bestn=ncur; memcpy(bestp,curp,sizeof(int)*ncur);
            if(rep){ printf("PAIRS %d iter %ld t=%.0f\n",ncur,iter,now()-t0); report_set("SET",2*ncur); }
            if(2*ncur>=2*bestn-2 && 2*ncur>=32 && (rep || iter%8==0)){
                int tot=asym_complete();
                if(tot>besttotal){ besttotal=tot; printf("TOTAL %d (pairs=%d) iter %ld t=%.0f\n",tot,ncur,iter,now()-t0); report_set("SET",tot); }
            }
        } else {
            while(ncur) remove_pair(ncur-1);
            for(int i=0;i<bestn;i++) add_pair(bestp[i]);
        }
    }
    printf("FINAL bestpairs %d besttotal %d iters %ld\n",bestn,besttotal,iter);
    while(ncur) remove_pair(ncur-1);
    for(int i=0;i<bestn;i++) add_pair(bestp[i]);
    report_set("FINALSET",2*ncur);
    return 0;
}
