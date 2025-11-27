#!/usr/bin/perl
push(@INC,"D:/inetpub/hosted/geeksoft.com/fed/");
require('gfed.pl');

use CGI;
$cgi = new CGI;
 
if($ARGV[0] eq ''){
  error("leagueID not specified");
}

$leagueid = $ARGV[0];
openleague($leagueid);

$login = $cgi->param('login');
$pass = $cgi->param('pass');

if($login eq ''){
  error("No User was specified");
  exit;
}

if(exists($roster{$login}) == 0){
  error("<b>$login</b> does not exist in this league");
  exit;
}

if($roster{$login}[$c_pass] eq encrypt($pass)){
  if($roster{$login}[$c_hasopp]){
    ($opplogin,$type,$title) = split(/\+/,$roster{$login}[$c_challenges]);
    $roster{$opplogin}[$c_challenges] = "";
    $roster{$opplogin}[$c_hasopp] = 0;
  }
  delete($roster{$login});

  openrp($leagueid);
  delete($rp{$login});
  saverp($leagueid);

  error("Your wrestler was deleted. You must re-login <a href=$script_path/login.cgi?$leagueid>here</a> to continue.");
  saveleague($leagueid);
}else{
  error("Invalid Password");
}

sub openrp{
  my($lid) = shift(@_);
  my($login);

  open(FILE,"$file_path$lid.rp") or error("Could not open Roleplay file: $lid.rp"),exit;

  while(<FILE>){
    $line = $_;
    chomp($line);
    if(length($line) > 5){
      ($login,$title,$msg,$time,$graded) = split(/\t/,$line);
      $rp{$login}[0] = $title;
      $msg =~ s/\|/\n/g;
      $rp{$login}[1] = $msg;
      $rp{$login}[2] = $time;
      $rp{$login}[3] = $graded
    }
  }
  close(FILE);
}

sub saverp{
  my($lid) = shift(@_);
  my($login);

  open(FILE,">".$file_path."$lid.rp") or error("Could not open Roleplay file"),exit;

  @keys = keys(%rp);
  foreach $key (@keys){
    $rp{$key}[1] =~ s/\n/\|/g;
    print FILE "$key\t$rp{$key}[0]\t$rp{$key}[1]\t$rp{$key}[2]\t$rp{$key}[3]\n";
  }
  close(FILE);
}
