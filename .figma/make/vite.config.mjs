export default {
  server: {
    watch: { ignored: ['**/_site', '**/_site/**'] },
    fs: {
      deny: [
        '.env', '.env.*', '*.{crt,pem,key,p12,pfx,cer,der}', '.npmrc',
        '.yarnrc.yml', '**/.git/**', '**/_site', '**/_site/**',
      ],
    },
  },
};
